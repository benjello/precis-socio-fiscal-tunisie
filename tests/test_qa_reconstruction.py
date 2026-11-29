"""Garde-fous de la reconstruction QA (scripts/qa_*.py) : résolveur de séries, classement, invariants."""
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

import qa_reconstruction_couverture as qc  # noqa: E402
import qa_tout  # noqa: E402


def _serie(tmp_path, monkeypatch, nom, contenu):
    (tmp_path / f"{nom}.csv").write_text(contenu, encoding="utf-8")
    monkeypatch.setattr(qc, "CACHE", tmp_path)


def test_format_large(tmp_path, monkeypatch):
    _serie(tmp_path, monkeypatch, "s", "annee,total\n2022,1.5\n2023,2.5\n")
    assert qc.charger_annuel("s", "total") == {2022: 1.5, 2023: 2.5}


def test_format_long_egalite_et_prefixe_unique(tmp_path, monkeypatch):
    _serie(tmp_path, monkeypatch, "s",
           "annee,indicateur,valeur\n2023,P.61 exportations,10\n2023,P.62 services,5\n")
    assert qc.charger_annuel("s", "P.61") == {2023: 10.0}
    assert qc.charger_annuel("s", "P.62 services") == {2023: 5.0}


def test_format_long_prefixe_ambigu_non_resolu(tmp_path, monkeypatch):
    _serie(tmp_path, monkeypatch, "s",
           "annee,indicateur,valeur\n2023,D.1 reçue,1\n2023,D.1 versée,2\n")
    assert qc.charger_annuel("s", "D.1") is None


def test_selecteur_pipe_et_colonne_absente_non_resolus(tmp_path, monkeypatch):
    _serie(tmp_path, monkeypatch, "s", "annee,indicateur,valeur\n2023,a,1\n")
    assert qc.charger_annuel("s", "|a|2020") is None
    assert qc.charger_annuel("s", "inconnue") is None
    assert qc.charger_annuel("absente", "x") is None


def test_classement():
    assert qa_tout.classe([99, 100, 101]) == "bouclée"
    assert qa_tout.classe([80, 82, 84]) == "stable"
    assert qa_tout.classe([30, 45, 60]) == "instable"
    assert qa_tout.classe([1800, 2200]) == "anomalie"
    assert qa_tout.classe([2, 2, 3]) == "anomalie"


def test_invariants_du_depot():
    assert qa_tout.verifier() == []


def test_nomenclature_typographie_vs_contenu():
    import qa_nomenclatures as qn
    assert qn.tronque_de("Impôts courants sur les revenus et le patri-", "Impôts courants sur les revenus et le patrimoine")
    assert not qn.tronque_de("Impôts directs", "Impôts courants sur les revenus")
    assert qn.noyau("Actions et titres d\u2019OPC") == qn.noyau("Actions et titres d'OPC")
    assert qn.noyau("Subventions d'investissement") != qn.noyau("Aides à l'investissement à recevoir")


def test_remplace_accepte_une_liste():
    ess = qa_tout.lire("qa-essais.csv")
    ids = {r["id"] for r in ess}
    liste = [c for r in ess for c in r["remplace"].split(";") if c]
    assert all(c in ids for c in liste)


def test_registre_mal_forme_signale_sans_planter(tmp_path, monkeypatch):
    (tmp_path / "qa-essais.csv").write_text("id,date,commit,remplace\nE1,2026,abc\n", encoding="utf-8")
    monkeypatch.setattr(qa_tout, "DEV", tmp_path)
    ess = qa_tout.lire("qa-essais.csv")
    assert any(v is None for r in ess for v in r.values())


def test_attendu_inclut_les_sous_lignes_1():
    """`sous_ligne` = 1 est la seule ligne de 49 cases (intérêts des APU, exportations…) : l'attendu
    doit les compter, et les intérêts doivent s'équilibrer entre emplois et ressources."""
    import qa_reconstruction_couverture as qc
    att = qc.attendu_par_operation(2023)
    assert att["exportations_biens"]["emplois"] > 0
    i = att["interets"]
    assert abs(i["emplois"] - i["ressources"]) / i["emplois"] < 0.02


def test_series_speciales_reproduisent_le_registre():
    """Les trois séries à forme particulière doivent redonner le montant que le registre fige."""
    import csv
    reg = {(r["serie"], r["colonne"]): float(r["montant_reference"])
           for r in csv.DictReader((SCRIPTS.parent / "precis/fr/postes-comptables.csv").open(encoding="utf-8"))
           if r["montant_reference"] and r["serie"] in ("compensation-parts", "minfin-recettes-non-fiscales",
                                                         "entreprises-publiques-effectifs-par-entreprise")}
    assert len(reg) == 3
    for (serie, colonne), fige in reg.items():
        s = qc.charger_annuel(serie, colonne)
        assert s, (serie, colonne)
        assert any(abs(v - fige) <= 0.05 for v in s.values()), (serie, fige)


def test_attendu_d41_inclut_la_correction_sifim():
    """Total imprimé par l'INS (p. 35, éd. 2021-2025) : 22 462,0 MD en 2023, emplois = ressources."""
    import qa_reconstruction_couverture as qc
    i = qc.attendu_par_operation(2023)["interets"]
    assert abs(i["emplois"] - 22462.0) < 0.1
    assert abs(i["emplois"] - i["ressources"]) < 0.1


def test_reconstruction_par_secteur():
    """Les intérêts de l'État comparés aux intérêts de l'administration centrale (et non de l'économie
    totale) doivent être proches de 100 % sur les années définitives (QC28)."""
    import csv
    rows = [r for r in qa_tout.lire("qa-secteurs.csv")
            if r["operation"] == "interets" and r["secteurs"] == "apu_centrale" and r["statut_annee_INS"] == "definitif"]
    assert rows
    c = [float(r["couverture_pct"]) for r in rows]
    assert 95 <= sum(c) / len(c) <= 105
