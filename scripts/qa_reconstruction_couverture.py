#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""QA de reconstruction — passe systémique sur TOUTES les opérations du registre.

Prolonge `qa_reconstruction_tva.py` du cas TVA à tout `postes-comptables.csv`. Sonde dev,
LECTURE SEULE sur les données (n'écrit que des fichiers dev neufs) ; ne touche ni le registre
ni le fil non committé.

Deux axes de « nature de l'écart », tenus séparés :

  1. MILLÉSIME — `montant_reference` est une valeur mise en cache. Pour chaque ligne dont la
     série est résolvable par année, on détecte l'année réelle du figé (celle de la série dont
     la valeur égale `montant_reference`) et on la compare à l'année de l'attendu INS. Un figé
     collé à une vieille année fausse la couverture sans qu'aucune ligne ne manque.

  2. BASE (aspect budgétaire) — l'attendu est en comptabilité nationale (INS, droits constatés) ;
     la plupart des reconstruits viennent de sources BUDGÉTAIRES / de CAISSE (minfin, budget,
     CNSS/CNRPS/CNAM, BCT-balance des paiements). Même à la bonne année, un écart résiduel peut
     être une pure différence de base — à documenter, pas à forcer. On étiquette donc chaque
     ligne budgétaire/comptanat.

Classes par ligne :
  - « à jour »            : figé ≈ valeur de la série à l'année de l'attendu ;
  - « millésime périmé »  : figé ≈ une AUTRE année de sa série (→ réalignable, bug de pin) ;
  - « hors série »        : figé ne correspond à aucune année (sous-composant / base différente) ;
  - « non résolu »        : série sans colonne simple ou sans axe annuel (ex. sélecteurs `|`).

Usage :  uv run scripts/qa_reconstruction_couverture.py
"""
from __future__ import annotations
import csv
from collections import defaultdict
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
FR = RACINE / "precis" / "fr"
CACHE = RACINE / "precis" / "_seriescache"
DEV = FR / "_dev"
RANG1 = {"snf", "sf", "apu", "menages", "rdm"}
# `sous_ligne` vaut 0 ou 1 et jamais les deux pour une même case (opération, secteur, côté) : 49 cases
# sur 280 en 2023 (intérêts des APU et des ménages, exportations…) n'ont QUE la ligne 1. Filtrer sur 0
# seul les retirait de l'attendu. Convention du dépôt : ("0", "1") (couverture_comptes.py).
SOUS_LIGNES_OPERATION = ("0", "1")
# La « Correction SIFIM » est une ligne de D.41 : le total imprimé par l'INS des intérêts versés par les
# administrations (22 462,0 MD en 2023, p. 35) la contient, et emplois = ressources à 0,1 MD près
# seulement avec elle (agent de lecture, 29/11 ; vérifié sur cnat-secteurs.csv). Elle est donc comptée
# avec l'opération « interets » dans l'attendu.
ALIAS_OPERATION = {"correction_sifim": "interets"}
BASE = "2015"

# Étiquetage grossier de la base d'une série (aspect budgétaire vs comptabilité nationale).
PREFIXES_BUDGETAIRES = (
    "recettes-fiscales", "budget-", "minfin", "finances-locales", "compensation-",
    "cnss-", "cnrps-", "cnam-", "bct-bdp", "entreprises-publiques",
)


def fr(v: float) -> str:
    return f"{v:,.1f}".replace(",", " ").replace(".", ",")


def base_de(serie: str) -> str:
    s = serie.lower()
    return "budgétaire/caisse" if any(s.startswith(p) for p in PREFIXES_BUDGETAIRES) else "autre"


def _charger_long(rd, colonne: str) -> dict[int, float] | None:
    """Série au format long (annee + indicateur|variable + valeur) : la colonne du registre
    désigne l'indicateur (égalité, sinon préfixe unique). Sélecteurs `|` : non résolus."""
    if colonne.startswith("|"):
        return None
    colv = next((c for c in ("valeur", "valeur_md") if c in (rd.fieldnames or [])), None)
    cle = next((c for c in ("indicateur", "variable", "rubrique") if c in (rd.fieldnames or [])), None)
    if colv is None or cle is None:
        return None
    lignes = list(rd)
    noms = {l[cle] for l in lignes}
    if colonne in noms:
        choisi = {colonne}
    else:
        choisi = {n for n in noms if n.startswith(colonne)}
    if len(choisi) != 1:
        return None
    out: dict[int, float] = {}
    for l in lignes:
        if l[cle] in choisi:
            try:
                out[int(l["annee"])] = float(l[colv])
            except (ValueError, TypeError):
                pass
    return out or None


def _charger_special(serie: str, colonne: str) -> dict[int, float] | None:
    """Deux séries du cache n'ont pas la forme « une colonne par année » ; leur lecture est écrite
    ici, vérifiée contre le montant du registre (compensation 2020 : 4 486,0 ; entreprises
    publiques 2020 : 2 062,4)."""
    p = CACHE / f"{serie}.csv"
    if not p.exists():
        return None
    with p.open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    out: dict[int, float] = {}
    if serie == "compensation-parts" and colonne == "total":
        # famille « budget », poste « total » ; le registre porte la subvention en ressource négative
        for l in rows:
            if l["famille"] == "budget" and l["poste"] == "total" and l["valeur_MDT"]:
                out[int(l["annee"])] = -float(l["valeur_MDT"])
    elif serie == "entreprises-publiques-effectifs-par-entreprise" and colonne.startswith("charges_personnel_md|"):
        # somme des entités listées, dernière édition de chaque exercice, relevé arabe (seul chiffré)
        ents = set(colonne.split("|", 1)[1].split(";"))
        for l in rows:
            if l["entite"] in ents and l["derniere_edition"] == "True" and l["charges_personnel_md"]:
                a = int(l["exercice"])
                out[a] = out.get(a, 0.0) + float(l["charges_personnel_md"])
    return out or None


def charger_poste(poste: dict) -> dict[int, float] | None:
    """Série d'une ligne du registre, EN MD : applique la colonne `facteur` du registre (0,001 pour une
    série en milliers de dinars, comme le fait `reconstruire_comptes.py`). Sans elle, la ligne
    « soins-assurance-maladie » (série CNAM en milliers) ressortait à 1 800 % de l'attendu."""
    if not (poste.get("serie") and poste.get("colonne")):
        return None
    s = charger_annuel(poste["serie"], poste["colonne"])
    f = poste.get("facteur")
    if s and f:
        s = {a: v * float(f) for a, v in s.items()}
    return s


def charger_annuel(serie: str, colonne: str) -> dict[int, float] | None:
    """{annee: valeur} si la série a un axe 'annee' ET la colonne existe telle quelle ; sinon None."""
    spec = _charger_special(serie, colonne)
    if spec:
        return spec
    p = CACHE / f"{serie}.csv"
    if not p.exists():
        return None
    with p.open(encoding="utf-8") as fh:
        rd = csv.DictReader(fh)
        if rd.fieldnames is None or "annee" not in rd.fieldnames:
            return None
        if colonne not in rd.fieldnames:
            return _charger_long(rd, colonne)
        out: dict[int, float] = {}
        for l in rd:
            try:
                an = int(l["annee"])
            except (ValueError, TypeError):
                continue
            v = l.get(colonne, "")
            if v not in (None, ""):
                try:
                    out[an] = float(v)
                except ValueError:
                    pass
        return out or None


def annee_du_fige(serie_annuelle: dict[int, float], fige: float) -> int | None:
    if not serie_annuelle:
        return None
    # match relatif 0,1 % ou absolu 0,1 MD
    cand = [a for a, v in serie_annuelle.items()
            if abs(v - fige) <= max(0.1, abs(fige) * 1e-3)]
    return max(cand) if cand else None


def attendu_par_operation(an_cible: int):
    """Réplique l'attendu de vues.py : somme RANG1, côté dominant, à l'année cible."""
    cache = [l for l in csv.DictReader((CACHE / "cnat-secteurs.csv").open(encoding="utf-8"))
             if l["base"] == BASE and int(l["annee"]) == an_cible and l["sous_ligne"] in SOUS_LIGNES_OPERATION]
    att = defaultdict(lambda: {"emplois": 0.0, "ressources": 0.0, "code": "", "lib": ""})
    for l in cache:
        if l["secteur"] in RANG1 and l["code_scn2008"]:
            o = ALIAS_OPERATION.get(l["operation"], l["operation"])
            att[o][l["cote"]] += float(l["valeur"])
            att[o]["code"] = l["code_scn2008"]
            att[o]["lib"] = att[o]["lib"] or l["libelle_ins"]
    return att


def annee_cible() -> int:
    defs = [int(l["annee"]) for l in csv.DictReader((CACHE / "cnat-secteurs.csv").open(encoding="utf-8"))
            if l["base"] == BASE and l["statut_annee"] == "definitif"]
    return max(defs)


def main() -> int:
    AN = annee_cible()
    att = attendu_par_operation(AN)
    postes = list(csv.DictReader((FR / "postes-comptables.csv").open(encoding="utf-8")))

    lignes = []
    for p in postes:
        mr = p.get("montant_reference") or ""
        if not mr:
            continue
        fige = float(mr)
        serie, colonne = p.get("serie", ""), p.get("colonne", "")
        ann = charger_poste(p)
        an_fige = annee_du_fige(ann, fige) if ann else None
        val_cible = ann.get(AN) if ann else None
        if ann is None:
            classe = "non résolu"
        elif val_cible is not None and abs(val_cible - fige) <= max(0.1, abs(fige) * 1e-3):
            classe = "à jour"
        elif an_fige is not None and an_fige != AN:
            classe = "millésime périmé"
        else:
            classe = "hors série"
        lignes.append({
            "operation": p["operation"], "code": p["code_scn"], "ancre": p["ancre"],
            "serie": serie, "colonne": colonne, "base": base_de(serie),
            "fige": fige, "an_fige": an_fige, "val_cible": val_cible, "classe": classe,
        })

    # Agrégat par opération : reconstruit figé vs reconstruit aligné (réalignement partiel :
    # on réaligne les lignes résolvables, on garde le figé pour les autres).
    ops = defaultdict(list)
    for l in lignes:
        ops[l["operation"]].append(l)

    rows_op = []
    for o, ls in ops.items():
        a = att.get(o, {})
        side = "emplois" if abs(a.get("emplois", 0.0)) >= abs(a.get("ressources", 0.0)) else "ressources"
        attendu = a.get(side, 0.0)
        recon_fige = sum(l["fige"] for l in ls)
        recon_aligne = sum((l["val_cible"] if l["val_cible"] is not None else l["fige"]) for l in ls)
        n_stale = sum(1 for l in ls if l["classe"] == "millésime périmé")
        rows_op.append({
            "operation": o, "code": ls[0]["code"], "attendu": attendu,
            "recon_fige": recon_fige, "recon_aligne": recon_aligne,
            "cov_fige": (100 * recon_fige / attendu if attendu else None),
            "cov_aligne": (100 * recon_aligne / attendu if attendu else None),
            "n_lignes": len(ls), "n_stale": n_stale,
            "bases": sorted(set(l["base"] for l in ls)),
        })
    rows_op.sort(key=lambda r: (r["code"] or "zz"))

    stale = [l for l in lignes if l["classe"] == "millésime périmé"]

    # ---- stdout : synthèse ----
    print(f"Année de l'attendu INS (dernière définitive) : {AN}")
    print(f"Lignes chiffrées du registre : {len(lignes)}")
    from collections import Counter
    c = Counter(l["classe"] for l in lignes)
    for k in ("à jour", "millésime périmé", "hors série", "non résolu"):
        print(f"   {k:>18} : {c.get(k,0)}")
    print(f"\nLIGNES À MILLÉSIME PÉRIMÉ (réalignables, bug de pin) : {len(stale)}")
    for l in stale:
        delta = (l["val_cible"] - l["fige"]) if l["val_cible"] is not None else None
        d = f"{fr(delta)} MD" if delta is not None else "—"
        print(f"   {l['code']:>7} {l['ancre']:<34} figé {fr(l['fige']):>9} (an {l['an_fige']}) → {AN} "
              f"{fr(l['val_cible']) if l['val_cible'] is not None else '—':>9}  Δ {d}")

    print(f"\nIMPACT COUVERTURE PAR OPÉRATION (figée → alignée {AN}) :")
    for r in rows_op:
        if r["attendu"]:
            flag = "  ⚠ mill." if r["n_stale"] else ""
            print(f"   {r['code']:>7} {r['operation']:<30} att {fr(r['attendu']):>9} | "
                  f"couv figée {r['cov_fige']:5.0f}% → alignée {r['cov_aligne']:5.0f}%{flag}")

    # ---- sidecars ----
    DEV.mkdir(parents=True, exist_ok=True)
    with (DEV / "qa-couverture-lignes.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["operation", "code_scn", "ancre", "serie", "base", "montant_reference", "annee_du_fige", f"valeur_{AN}", "classe"])
        for l in lignes:
            w.writerow([l["operation"], l["code"], l["ancre"], l["serie"], l["base"],
                        f"{l['fige']:.1f}", l["an_fige"] or "", f"{l['val_cible']:.1f}" if l["val_cible"] is not None else "",
                        l["classe"]])
    with (DEV / "qa-couverture-operations.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["code_scn", "operation", "attendu_MDT", "recon_fige_MDT", "recon_aligne_MDT",
                    "couv_fige_pct", "couv_aligne_pct", "n_lignes", "n_millesime_perime"])
        for r in rows_op:
            w.writerow([r["code"], r["operation"], f"{r['attendu']:.1f}", f"{r['recon_fige']:.1f}",
                        f"{r['recon_aligne']:.1f}",
                        f"{r['cov_fige']:.1f}" if r['cov_fige'] is not None else "",
                        f"{r['cov_aligne']:.1f}" if r['cov_aligne'] is not None else "",
                        r["n_lignes"], r["n_stale"]])

    ecrire_qmd(AN, lignes, rows_op, stale, c)
    print("\n→ écrit : precis/fr/_dev/qa-couverture-{lignes,operations}.csv  et  precis/fr/dev-qa-couverture.qmd")
    return 0


def ecrire_qmd(AN, lignes, rows_op, stale, compteur):
    L = []
    L.append("---")
    L.append('title: "QA · Couverture du registre — compare-t-on la bonne année, la bonne base ?"')
    L.append('subtitle: "Passe systémique dev — prolonge la sonde TVA à toutes les opérations. Hors menu."')
    L.append("format:\n  html:\n    toc: true")
    L.append("---")
    L.append("")
    L.append("::: {.callout-warning title=\"Page de contrôle interne (mode dev)\"}")
    L.append("Sonde de dogfooding, pas une page de lecture. La vue de couverture `vue-comptes.qmd` "
             "lit un `montant_reference` **figé** et le compare à l'attendu INS. Cette page teste deux "
             "sources d'erreur : le **millésime** du figé, et la **base** (budgétaire/caisse vs "
             "comptabilité nationale).")
    L.append(":::")
    L.append("")
    L.append("## Ce que la passe trouve")
    L.append("")
    L.append(f"Année de l'attendu INS (dernière définitive) : **{AN}**. "
             f"Lignes chiffrées du registre : **{len(lignes)}**.")
    L.append("")
    L.append("| Classe de la ligne | Nombre | Sens |")
    L.append("|---|---:|---|")
    L.append(f"| à jour | {compteur.get('à jour',0)} | figé = valeur de la série en {AN} ✔ |")
    L.append(f"| **millésime périmé** | **{compteur.get('millésime périmé',0)}** | figé collé à une autre année → **réalignable**, bug de pin |")
    L.append(f"| hors série | {compteur.get('hors série',0)} | figé = sous-composant / base différente (pas un bug d'année) |")
    L.append(f"| non résolu | {compteur.get('non résolu',0)} | série sans colonne simple ou sans axe annuel |")
    L.append("")
    if stale:
        L.append("## Lignes à millésime périmé — le défaut TVA n'est pas isolé")
        L.append("")
        L.append("Ces lignes figent une **vieille année** de leur propre série ; la vue de couverture "
                 f"les compare pourtant à l'attendu {AN}. Réalignables sans chercher aucune ligne manquante.")
        L.append("")
        L.append(f"| Opération | Ancre | Figé (MD) | Année réelle | Valeur {AN} (MD) | Δ réalignement |")
        L.append("|---|---|---:|---:|---:|---:|")
        for l in stale:
            delta = (l["val_cible"] - l["fige"]) if l["val_cible"] is not None else None
            L.append(f"| {l['code']} · {l['operation']} | `{l['ancre']}` | {fr(l['fige'])} | "
                     f"**{l['an_fige']}** | {fr(l['val_cible']) if l['val_cible'] is not None else '—'} | "
                     f"{('**'+fr(delta)+'**') if delta is not None else '—'} |")
        L.append("")
    L.append("## Impact sur la couverture, opération par opération")
    L.append("")
    L.append("« Couverture figée » = ce qu'affiche `vue-comptes.qmd` aujourd'hui ; « couverture alignée » "
             f"= en résolvant chaque ligne résolvable à {AN} (figé conservé pour les lignes non résolvables). "
             "L'écart entre les deux colonnes est l'erreur de millésime propagée en silence.")
    L.append("")
    L.append(f"| Code | Opération | Attendu INS (MD) | Couv. **figée** | Couv. **alignée {AN}** | Bases du reconstruit |")
    L.append("|---|---|---:|---:|---:|---|")
    for r in rows_op:
        if not r["attendu"]:
            continue
        flag = " ⚠" if r["n_stale"] else ""
        cf = f"{r['cov_fige']:.0f} %" if r['cov_fige'] is not None else "—"
        ca = f"{r['cov_aligne']:.0f} %" if r['cov_aligne'] is not None else "—"
        L.append(f"| {r['code']} | {r['operation']}{flag} | {fr(r['attendu'])} | {cf} | **{ca}** | {', '.join(r['bases'])} |")
    L.append("")
    L.append("## L'aspect budgétaire — un second axe, à ne pas confondre avec le millésime")
    L.append("")
    L.append("Presque tout reconstruit vient de sources **budgétaires ou de caisse** (minfin, budget de "
             "l'État, CNSS/CNRPS/CNAM, balance des paiements BCT), alors que l'attendu est en "
             "**comptabilité nationale** (INS, droits constatés). Conséquences, même à la bonne année :")
    L.append("")
    L.append("- un résidu faible et de signe variable = **décalage de base** (caisse vs droits constatés) "
             "→ à **documenter**, pas à forcer (cas TVA : ±0,6 % en 2023) ;")
    L.append("- une couverture **très partielle** (P.2 ~2 %, D.1 ~35 %) = le registre ne tient qu'un ou "
             "deux secteurs/sous-composants, pas un bug d'année — à compléter côté contenu, pas côté QA ;")
    L.append("- une couverture **> 100 %** (ex. D.75) = base franchement différente → fausse précision, "
             "l'écart est l'information, pas la couverture.")
    L.append("")
    L.append("Le millésime et la base sont **orthogonaux** : réaligner l'année corrige le premier, jamais "
             "le second. Cette page les tient séparés exprès.")
    L.append("")
    L.append("## Verdict de la passe")
    L.append("")
    L.append(f"Le `montant_reference` périmé **n'est pas** propre à la TVA : **{len(stale)} ligne(s)** du "
             "registre figent une vieille année et faussent la couverture affichée. La question utile que "
             "pose `vue-comptes.qmd` n'est pas « couvre-t-on ? » mais « **compare-t-on la même année et la "
             "même base ?** ». Correctif de fond (hors de cette sonde, à l'auteur) : faire calculer le "
             f"reconstruit à l'année de l'attendu, ou réaligner les `montant_reference`. *Cette page ne "
             "modifie rien.*")
    L.append("")
    L.append("---")
    L.append("*Engendré par `scripts/qa_reconstruction_couverture.py`. Lecture seule sur les données ; "
             "sidecars : `_dev/qa-couverture-lignes.csv`, `_dev/qa-couverture-operations.csv`.*")
    (FR / "dev-qa-couverture.qmd").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
