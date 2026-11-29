"""Le déficit publié se reconstruit à partir des séries budgétaires du cache.

Identité : recettes totales − dons extérieurs − privatisation − revenus confisqués
− dépenses hors dette − intérêts = déficit (note (*) des classeurs `indicateurs_fp_*.xls` :
déficit « hors privatisation, dons extérieurs et revenus confisqués »).
"""
import csv
from pathlib import Path

CACHE = Path(__file__).resolve().parent.parent / "precis" / "_seriescache"


def _lire(nom):
    with (CACHE / f"{nom}.csv").open(encoding="utf-8") as f:
        return {r["annee"]: r for r in csv.DictReader(f)}


def _f(v):
    return float(v) if v not in ("", None) else 0.0


def test_solde_boucle_sur_toutes_les_annees():
    rec, solde = _lire("budget-recettes-totales"), _lire("budget-solde-dette")
    dep, dette = _lire("budget-desagregation-nature"), _lire("budget-service-dette")
    annees = sorted(set(rec) & set(solde) & set(dep) & set(dette))
    assert len(annees) >= 40
    for a in annees:
        residu = (_f(rec[a]["recettes_totales_MDT"]) - _f(rec[a]["dons_exterieurs_MDT"])
                  - _f(rec[a]["privatisation_MDT"]) - _f(rec[a]["revenus_confisques_MDT"])
                  - _f(dep[a]["total_hors_dette_MDT"]) - _f(dette[a]["interets_MDT"])
                  - _f(solde[a]["deficit_MDT"]))
        assert abs(residu) <= 1.0, f"{a} : résidu {residu:.1f} MD"


def test_recettes_realisees_vote_realise_egales_recettes_totales():
    """Le réalisé de `budget-recettes-vote-realise` reprend `budget-recettes-totales`."""
    tot = _lire("budget-recettes-totales")
    with (CACHE / "budget-recettes-vote-realise.csv").open(encoding="utf-8") as f:
        lignes = [r for r in csv.DictReader(f) if r["etat"] == "realise"]
    assert len(lignes) >= 14
    for r in lignes:
        assert abs(float(r["recettes_totales_MDT"]) - float(tot[r["annee"]]["recettes_totales_MDT"])) <= 0.2, r["annee"]
