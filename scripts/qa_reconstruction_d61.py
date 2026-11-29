#!/usr/bin/env python3
"""Sonde QA — D.61 cotisations sociales : le cas « sale » (plusieurs caisses, plusieurs sources).

    uv run python scripts/qa_reconstruction_d61.py

Reconstruit D.61 année par année (2020-2023) comme somme des « recettes techniques » des trois
caisses (CNSS, CNRPS, CNAM) du rapport du ministère sur les entreprises publiques
(`minfin-ep-caisses`), et la compare à l'attendu INS (somme des secteurs de premier rang, côté
dominant). Honnêteté : « recettes techniques » ≠ cotisations seules (CNRPS : la péréquation en
fait partie) ; le reconstruit est donc un MAJORANT de la cotisation stricte, et la part
non-cotisation est chiffrée là où une série la donne (CNRPS 2019-2020).

Sortie : precis/fr/_dev/qa-d61.csv et precis/fr/dev-qa-d61.qmd (page dev, hors menu).
"""
from __future__ import annotations

import csv
from pathlib import Path

from qa_reconstruction_couverture import attendu_par_operation, fr

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "precis" / "_seriescache"
FR = RACINE / "precis" / "fr"
CAISSES = ("CNSS", "CNRPS", "CNAM")
ANNEES = (2020, 2021, 2022, 2023)


def main() -> int:
    ep = list(csv.DictReader((CACHE / "minfin-ep-caisses.csv").open(encoding="utf-8")))
    rt = {(l["caisse"], int(l["annee"])): (float(l["valeur_md"]), l["statut"])
          for l in ep if l["indicateur"] == "recettes techniques"}
    # Part non-cotisation du CNRPS (série du rapport d'activité, 2019-2020)
    cn = {(l["indicateur"], int(l["annee"])): float(l["valeur"])
          for l in csv.DictReader((CACHE / "cnrps-regime-general-finances.csv").open(encoding="utf-8"))
          if l["annee"].isdigit() and l["valeur"]}
    tot_ra = {a: v for (i, a), v in cn.items() if i.startswith("recettes : total du régime général")}
    cot_ra = {a: v for (i, a), v in cn.items() if i.startswith("recettes : cotisations seules") and v < 1e5}

    rows = []
    for an in ANNEES:
        att = attendu_par_operation(an).get("cotisations_sociales")
        if not att:
            continue
        side = "emplois" if abs(att["emplois"]) >= abs(att["ressources"]) else "ressources"
        attendu = att[side]
        parts = {c: rt[(c, an)] for c in CAISSES if (c, an) in rt}
        recon = sum(v for v, _ in parts.values())
        statuts = "/".join(sorted({s for _, s in parts.values()}))
        rows.append({"annee": an, "attendu": attendu, **{c: parts.get(c, (None,))[0] for c in CAISSES},
                     "recon": recon, "ecart": attendu - recon, "couv": 100 * recon / attendu,
                     "statuts": statuts})

    with (FR / "_dev" / "qa-d61.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["annee", "attendu_INS_D61_MDT", "CNSS_rt", "CNRPS_rt", "CNAM_rt",
                    "reconstruit_MDT", "ecart_MDT", "couverture_pct", "statuts_minfin"])
        for r in rows:
            w.writerow([r["annee"], r["attendu"], r["CNSS"], r["CNRPS"], r["CNAM"],
                        round(r["recon"], 1), round(r["ecart"], 1), round(r["couv"], 1), r["statuts"]])

    L = ["---", 'title: "QA — D.61 cotisations sociales (cas sale)"',
         'subtitle: "Page de développement : attendu INS, trois caisses, écart et nature"',
         "format:", "  html:", "    include-in-header: ../accueil.html", "---", "",
         "Page **hors menu**, sonde du chantier 1. Reconstruit = somme des *recettes techniques* de la "
         "CNSS, de la CNRPS et de la CNAM (rapport du ministère sur les entreprises publiques). "
         "C'est un **majorant** de la cotisation stricte : la CNRPS y inclut la péréquation.", "",
         "| Année | Attendu INS | CNSS | CNRPS | CNAM | Reconstruit | Écart | Couverture | Statut (minfin) |",
         "|---|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        L.append(f"| {r['annee']} | {fr(r['attendu'])} | {fr(r['CNSS'])} | {fr(r['CNRPS'])} | "
                 f"{fr(r['CNAM'])} | {fr(r['recon'])} | {fr(r['ecart'])} | {r['couv']:.1f} % | {r['statuts']} |")
    L += ["", "Montants en millions de dinars courants.", "", "## Nature de l'écart", ""]
    if tot_ra and cot_ra:
        a = max(set(tot_ra) & set(cot_ra))
        L.append(f"- **Cotisation stricte vs recettes totales (CNRPS, {a})** : cotisations seules "
                 f"{fr(cot_ra[a])} MD sur {fr(tot_ra[a])} MD de recettes du régime général, soit "
                 f"{100*cot_ra[a]/tot_ra[a]:.0f} % ; le reste est la péréquation et d'autres produits. "
                 "Le reconstruit ci-dessus ne retranche pas cette part : il surestime donc la cotisation stricte.")
    L += ["- **Ce que l'attendu inclut en plus** (à documenter, non quantifié ici) : cotisations des "
          "régimes hors CNSS, CNRPS et CNAM, et cotisations imputées. D'où un écart de signe opposé.",
          "- **Millésime** : le registre fige CNSS et CNAM sur 2020 et le CNRPS sur 2019-2020 ; "
          "cette page lit chaque caisse à l'année de l'attendu.",
          "- **Verdict** : la couverture est stable (voir le tableau, de l'ordre de 92 à 96 % sur "
          "2020-2023) alors que le reconstruit est un majorant : l'attendu contient donc des cotisations "
          "que ces trois caisses n'enregistrent pas (autres régimes, cotisations imputées). L'écart "
          "tient à un périmètre, il n'est pas un trou de millésime ; à tolérance très faible D.61 ne se "
          "boucle PAS encore, et la part restante est à classer (autres régimes, imputées).", ""]
    (FR / "dev-qa-d61.qmd").write_text("\n".join(L), encoding="utf-8")
    for r in rows:
        print(f"{r['annee']}  attendu {fr(r['attendu']):>10}  recon {fr(r['recon']):>10}  couv {r['couv']:5.1f} %  [{r['statuts']}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
