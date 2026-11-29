#!/usr/bin/env python3
"""Sonde QA — reconstruction de TOUTES les années où l'attendu INS existe.

    uv run python scripts/qa_reconstruction_annees.py

Pour chaque opération du registre `postes-comptables.csv` et chaque année de l'attendu INS
(base 2015, dernière édition publiée pour l'année), reconstruit = somme des lignes du registre
lues SUR LEUR SÉRIE à cette année. Une opération n'est comparée que si TOUTES ses lignes
résolubles sont présentes cette année-là (« complet ») ; sinon la ligne est « partielle » et
la couverture n'est pas interprétable. But : repérer, opération par opération, les années et
les sources qui tiennent (couverture stable proche de 100 %) et celles qui manquent.

Sortie : precis/fr/_dev/qa-annees.csv et precis/fr/dev-qa-annees.qmd (page dev, hors menu).
"""
from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

from qa_reconstruction_couverture import RANG1, charger_annuel, fr

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "precis" / "_seriescache"
FR = RACINE / "precis" / "fr"


def attendu_toutes_annees():
    """{(operation, annee): (attendu, statut)} — dernière édition par année, côté dominant."""
    rows = [l for l in csv.DictReader((CACHE / "cnat-secteurs.csv").open(encoding="utf-8"))
            if l["base"] == "2015" and l["sous_ligne"] == "0" and l["secteur"] in RANG1 and l["code_scn2008"]]
    ed = {}
    for l in rows:
        a = int(l["annee"])
        ed[a] = max(ed.get(a, ""), l["edition"])
    acc = defaultdict(lambda: {"emplois": 0.0, "ressources": 0.0})
    stat = {}
    for l in rows:
        a = int(l["annee"])
        if l["edition"] != ed[a]:
            continue
        acc[(l["operation"], a)][l["cote"]] += float(l["valeur"])
        stat[a] = l["statut_annee"]
    out = {}
    for (o, a), d in acc.items():
        side = "emplois" if abs(d["emplois"]) >= abs(d["ressources"]) else "ressources"
        out[(o, a)] = (d[side], stat[a])
    return out, sorted(ed)


def main() -> int:
    att, annees = attendu_toutes_annees()
    postes = list(csv.DictReader((FR / "postes-comptables.csv").open(encoding="utf-8")))
    ops = defaultdict(list)
    for p in postes:
        ops[p["operation"]].append(p)

    res = []          # lignes du csv
    pivot = {}        # (op, annee) -> couverture si complet
    resolubles = {}   # op -> (n lignes résolubles, n lignes)
    for o, ps in ops.items():
        series = []
        for p in ps:
            if not (p.get("montant_reference") and p.get("serie") and p.get("colonne")):
                continue
            s = charger_annuel(p["serie"], p["colonne"])
            if s:
                series.append((p["ancre"], s))
        resolubles[o] = (len(series), sum(1 for p in ps if p.get("montant_reference")))
        for a in annees:
            if (o, a) not in att or not series:
                continue
            attendu, statut = att[(o, a)]
            presentes = [(an, s[a]) for an, s in series if a in s]
            recon = sum(v for _, v in presentes)
            complet = len(presentes) == len(series)
            cov = 100 * recon / attendu if attendu else None
            res.append([o, a, round(attendu, 1), round(recon, 1), len(presentes), len(series),
                        "complet" if complet else "partiel",
                        round(cov, 1) if cov is not None else "", statut])
            if complet and cov is not None:
                pivot[(o, a)] = cov

    with (FR / "_dev" / "qa-annees.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["operation", "annee", "attendu_MDT", "reconstruit_MDT", "lignes_presentes",
                    "lignes_resolubles", "etat", "couverture_pct", "statut_annee_INS"])
        w.writerows(res)

    # ---- page dev ----
    L = ["---", 'title: "QA — reconstruction année par année"',
         'subtitle: "Page de développement : couverture par opération et par année, lignes complètes seulement"',
         "format:", "  html:", "    include-in-header: ../accueil.html", "---", "",
         "Page **hors menu**, sonde du chantier 1. Pour chaque opération et chaque année de l'attendu "
         "INS (base 2015, dernière édition), le reconstruit est la somme des lignes du registre lues sur "
         "leur série. Une cellule n'est remplie que si **toutes** les lignes résolubles de l'opération "
         "existent cette année-là ; un tiret signale une année non reconstruite. Les montants sont en "
         "dinars courants. Lecture : une couverture **stable proche de 100 %** désigne une bonne source ; "
         "une couverture **stable mais éloignée** désigne un écart de périmètre ; une couverture **qui "
         "bouge** désigne un problème de série.", ""]
    L.append("| Opération | Lignes résolubles | " + " | ".join(str(a) for a in annees) + " |")
    L.append("|---|---:|" + "---:|" * len(annees))
    sans = []
    for o in sorted(ops, key=lambda x: (x)):
        n, tot = resolubles[o]
        cells = []
        for a in annees:
            c = pivot.get((o, a))
            cells.append(f"{c:.0f} %" if c is not None else "—")
        if all(c == "—" for c in cells):
            sans.append((o, n, tot))
        L.append(f"| {o} | {n}/{tot} | " + " | ".join(cells) + " |")
    # Classement automatique par opération, sur les années complètes.
    def classe(o):
        cs = [pivot[(o, a)] for a in annees if (o, a) in pivot]
        if not cs:
            return None
        moy, ecart = sum(cs) / len(cs), max(cs) - min(cs)
        if max(cs) > 300 or moy < 5:
            return ("anomalie d'unité ou de périmètre", moy, ecart, len(cs))
        if ecart <= 6 and abs(moy - 100) <= 6:
            return ("bouclée : source à garder", moy, ecart, len(cs))
        if ecart <= 12:
            return ("stable mais éloignée : écart de périmètre à classer", moy, ecart, len(cs))
        return ("instable : problème de série ou de base", moy, ecart, len(cs))

    L += ["", "## Lecture automatique, opération par opération", "",
          "| Opération | Années complètes | Couverture moyenne | Amplitude | Lecture |", "|---|---:|---:|---:|---|"]
    for o in sorted(ops):
        c = classe(o)
        if c:
            L.append(f"| {o} | {c[3]} | {c[1]:.0f} % | {c[2]:.0f} pts | {c[0]} |")
    L += ["", "## Opérations sans aucune année reconstruite", ""]
    for o, n, tot in sans:
        L.append(f"- **{o}** : {n} ligne(s) résoluble(s) sur {tot} chiffrée(s) — "
                 + ("séries à ouvrir (sélecteur `|`, unité ou format)" if n < tot else
                    "aucune année commune à toutes les lignes ou pas d'attendu INS"))
    L.append("")
    (FR / "dev-qa-annees.qmd").write_text("\n".join(L), encoding="utf-8")

    for o in sorted(ops):
        c = classe(o)
        if c:
            print(f"  >> {o:34s} {c[0]}  (moy {c[1]:.0f} %, amplitude {c[2]:.0f})")
    print(f"{len(res)} cellules ; {len(pivot)} complètes ; années {annees[0]}-{annees[-1]}")
    for o in sorted(ops):
        cs = [f"{pivot[(o,a)]:.0f}" if (o, a) in pivot else "-" for a in annees]
        print(f"{o:34s} {resolubles[o][0]}/{resolubles[o][1]}  " + " ".join(f"{c:>4}" for c in cs))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
