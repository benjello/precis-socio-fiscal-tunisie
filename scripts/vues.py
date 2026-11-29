#!/usr/bin/env python3
"""Engendre le « sommaire par les comptes » : la Vue A au niveau OPÉRATION, avec couverture.

    uv run python scripts/vues.py

Pour chaque opération des comptes nationaux, la page affiche trois chiffres :
  - ATTENDU   : le montant publié par l'INS (cache `cnat-secteurs`, dernière édition, dernière
                année définitive), somme des secteurs de premier rang {snf, sf, apu, menages, rdm}
                du côté dominant — ni double compte (les sous-secteurs sont exclus), ni oubli du
                reste du monde ;
  - RECONSTRUIT : la somme des montants des sections de l'ouvrage rattachées à l'opération
                (registre `postes-comptables.csv`), lu à l'année de l'attendu ; une valeur « figée » est la
                photo d'une année antérieure, non réalignée ;
  - COUVERTURE : reconstruit / attendu, indicatif (un montant du registre peut ne couvrir qu'un
                secteur ou un sous-composant ; au-delà de 100 %, le reconstruit repose sur une base
                différente de l'INS — l'écart est l'information utile).

Le sous-jacent est partagé avec les plans A/B/mixte (même registre, même sélecteur). Cette vue
descend sous le volume : elle range par CASE DES COMPTES, ce qu'aucune table des matières ne fait.

Sortie : precis/fr/vue-comptes.qmd (page générale, rendue par build.sh).
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

import yaml

from engendrer_plans import construire_selecteur, verifier
from qa_reconstruction_couverture import ALIAS_OPERATION, SOUS_LIGNES_OPERATION, charger_poste

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "precis" / "fr"
CACHE = RACINE / "precis" / "_seriescache"
PARTIES = FR / "parties.yml"

# Secteurs de premier rang : exhaustifs et disjoints (apu = centrale+locale+secu, etc.).
RANG1 = {"snf", "sf", "apu", "menages", "rdm"}

# Ordre canonique des comptes (séquence des comptes nationaux).
ORDRE_COMPTES = [
    "Compte de production",
    "Compte d'exploitation",
    "Compte d'affectation des revenus primaires",
    "Compte de distribution secondaire du revenu",
    "Compte de redistribution du revenu en nature",
    "Compte d'utilisation du revenu disponible",
    "Compte de capital",
    "Compte financier",
    "Compte extérieur des biens et services",
    "Compte extérieur des revenus primaires",
    "Compte extérieur des transferts courants",
]


def fr(v) -> str:
    return f"{v:,.1f}".replace(",", " ").replace(".", ",")


def lien_section(p: dict) -> str:
    v, ch, a = p["volume"], p["chapitre"], p["ancre"]
    if not ch:
        return f"{v}.html#{a}"          # page générale (annexe…)
    if ch == "index":
        return f"{v}/index.html#{a}"
    return f"{v}/{ch}.html#{a}"


def main() -> int:
    postes = list(csv.DictReader((FR / "postes-comptables.csv").open(encoding="utf-8")))
    cache = [l for l in csv.DictReader((CACHE / "cnat-secteurs.csv").open(encoding="utf-8")) if str(l["base"]) == "2015"]
    defin = [l for l in cache if l["statut_annee"] == "definitif"]
    ed = max(l["edition"] for l in defin)
    an = max(int(l["annee"]) for l in defin if l["edition"] == ed)
    lig = [l for l in cache if l["edition"] == ed and int(l["annee"]) == an and l["sous_ligne"] in SOUS_LIGNES_OPERATION]

    # Attendu INS par opération : secteurs de premier rang, côté dominant.
    att = defaultdict(lambda: {"emplois": 0.0, "ressources": 0.0, "lib": "", "code": "", "compte": ""})
    for l in lig:
        if l["secteur"] in RANG1 and l["code_scn2008"]:
            o = ALIAS_OPERATION.get(l["operation"], l["operation"])
            att[o][l["cote"]] += float(l["valeur"])
            att[o]["lib"] = att[o]["lib"] or l["libelle_ins"]
            att[o]["code"] = l["code_scn2008"]
            att[o]["compte"] = att[o]["compte"] or l["compte"]

    # Reconstruit par opération : sections du registre. Chaque montant est lu SUR SA SÉRIE à
    # l'année de l'attendu quand la série se résout ; sinon on garde `montant_reference`, marqué
    # « figé » (c'est une photo d'une année passée, pas la valeur de l'année de l'attendu).
    recon = defaultdict(list)
    for p in postes:
        mr = p["montant_reference"]
        p["_valeur"], p["_etat"] = None, "non chiffré"
        if mr:
            ann = charger_poste(p)
            if ann and an in ann:
                p["_valeur"], p["_etat"] = ann[an], f"{an}"
            else:
                p["_valeur"], p["_etat"] = float(mr), "figé"
        recon[p["operation"]].append(p)

    # Compte d'une opération documentée : celui de l'INS, sinon celui d'un poste.
    def compte_de(o: str) -> str:
        return att[o]["compte"] if o in att and att[o]["compte"] else (recon[o][0]["compte"] if recon.get(o) else "Autres")

    par_compte = defaultdict(list)
    for o in recon:
        par_compte[compte_de(o)].append(o)

    vues = yaml.safe_load(PARTIES.read_text(encoding="utf-8"))["vues"]
    selecteur = construire_selecteur(vues)("vue-comptes")

    out = []
    out.append("---")
    out.append('title: "La vue par opération des comptes"')
    out.append('subtitle: "Chaque opération : l\'attendu de l\'INS, ce que l\'ouvrage reconstruit, la couverture"')
    out.append("format:")
    out.append("  html:")
    out.append("    include-in-header: ../accueil.html")
    out.append("---")
    out.append("")
    out.append(selecteur)
    out.append("")
    out.append(
        f"Les sections de l'ouvrage, rangées par **case des comptes nationaux** et non par volume. "
        f"Pour chaque opération : l'**attendu** de l'INS (éd. {ed}, année {an}, secteurs résidents et "
        f"reste du monde), le **reconstruit** (somme des montants des sections documentées), et la "
        f"**couverture**. La couverture est *indicative* : un montant peut ne couvrir qu'un secteur ou "
        f"un sous-composant ; au-delà de 100 %, le reconstruit repose sur une base différente de l'INS, "
        f"et l'écart est l'information utile. Page engendrée par `scripts/vues.py` ; elle vaut ce que "
        f"vaut le registre, encore partiel ({len(recon)} opérations documentées)."
    )
    out.append("")

    comptes_tries = [c for c in ORDRE_COMPTES if c in par_compte] + [c for c in par_compte if c not in ORDRE_COMPTES]
    for compte in comptes_tries:
        out.append(f"## {compte}")
        out.append("")
        ops = sorted(par_compte[compte], key=lambda o: (att[o]["code"] or "zz", o))
        for o in ops:
            a = att.get(o, {})
            code = a.get("code") or recon[o][0]["code_scn"]
            lib = a.get("lib") or o.replace("_", " ")
            side = "emplois" if abs(a.get("emplois", 0.0)) >= abs(a.get("ressources", 0.0)) else "ressources"
            attendu = a.get(side, 0.0)
            chiffres = [p["_valeur"] for p in recon[o] if p["_valeur"] is not None]
            n_fige = sum(1 for p in recon[o] if p["_etat"] == "figé")
            reconstruit = sum(p["_valeur"] for p in recon[o] if p["_valeur"] is not None and p["_etat"] != "figé")
            fige = sum(p["_valeur"] for p in recon[o] if p["_etat"] == "figé")
            if attendu:
                pct = 100 * reconstruit / attendu
                badge = f"couverture **{pct:.0f} %**"
                if pct > 115:
                    badge += " · ⚠ le reconstruit dépasse l'INS (bases différentes)"
                att_txt = f"attendu INS **{fr(attendu)} MD**"
            else:
                badge = "couverture **—** (attendu INS non disponible sur cette base)"
                att_txt = "attendu INS **—**"
            n_ch = len(chiffres)
            n_tot = len(recon[o])
            out.append(
                f"### {code} · {lib}\n\n"
                f"{att_txt} · reconstruit **{fr(reconstruit)} MD**{f' (+ {fr(fige)} MD figés sur une autre année, hors couverture)' if n_fige else ''} "
                f"({n_ch}/{n_tot} section{'s' if n_tot > 1 else ''} chiffrée{'s' if n_ch > 1 else ''}"
                f"{f', dont {n_fige} figée' + ('s' if n_fige > 1 else '') + ' sur une année antérieure' if n_fige else ''}) · {badge}\n"
            )
            for p in recon[o]:
                m = (f"{fr(p['_valeur'])} MD ({p['_etat']})" if p["_valeur"] is not None else "non chiffré")
                src = f" · source {p['source']}" if p["source"] else ""
                flux = f"{p['secteur_verse'] or '—'} → {p['secteur_recoit'] or '—'}"
                out.append(f"- [{p['ancre']}]({lien_section(p)}) · {p['volume']} · {flux} · {m}{src}")
            out.append("")

    (FR / "vue-comptes.qmd").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"→ precis/fr/vue-comptes.qmd  ({len(recon)} opérations, {len(comptes_tries)} comptes)")
    return 0


if __name__ == "__main__":
    if "--verifier" in sys.argv:
        raise SystemExit(verifier([FR / "vue-comptes.qmd"], main))
    raise SystemExit(main())
