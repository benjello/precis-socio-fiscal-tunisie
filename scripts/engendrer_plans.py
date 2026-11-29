#!/usr/bin/env python3
"""Engendre deux pages de PLAN à partir de l'accueil (`index.qmd`) : par les comptes (A), par thème (B).

    uv run python scripts/engendrer_plans.py

But : offrir, sans déplacer aucun volume, deux entrées dans la table des matières (RFC 0001) :
le plan A par les comptes, structure de l'ouvrage, et le plan B thématique, aide à la lecture.
La « voie mixte », qui reprenait la table B avec un lien vers le sommaire par les comptes, a été
supprimée le 29/11/2026 : ce lien est désormais une phrase de la page B.
Les descriptions de volume ne sont pas recopiées : on réutilise les BLOCS de l'accueil,
simplement réordonnés selon `precis/fr/parties.yml`. Le reste du site est identique.

Entrées :
  precis/fr/index.qmd    — source unique des blocs de volume (lien + description) ;
  precis/fr/parties.yml  — les deux plans : parties ordonnées, volumes, chapôs, à-venir.
Sorties (pages générales, rendues par build.sh) :
  precis/fr/plan-comptes.qmd, plan-thematique.qmd.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
FR = RACINE / "precis" / "fr"
INDEX = FR / "index.qmd"
PARTIES = FR / "parties.yml"


def blocs_de_volume() -> dict[str, str]:
    """Découpe le `.sommaire-parties` de l'accueil en blocs, un par volume existant.

    La clé est le dossier du volume (`./cadre/` → `cadre`). Le bloc garde la puce,
    le lien et sa description indentée, tels quels.
    """
    texte = INDEX.read_text(encoding="utf-8")
    m = re.search(r"::: \{\.sommaire-parties\}\n(.*?)\n:::", texte, re.S)
    if not m:
        sys.exit("index.qmd : bloc .sommaire-parties introuvable.")
    corps = m.group(1)
    lignes = corps.split("\n")
    blocs: dict[str, str] = {}
    cle = None
    tampon: list[str] = []

    def ferme():
        if cle is not None:
            blocs[cle] = "\n".join(tampon).rstrip()

    debut = re.compile(r"^- \[[^\]]+\]\(\./([a-z_]+)/\)")
    for ligne in lignes:
        d = debut.match(ligne)
        coupe = d or ligne.startswith("### ") or ligne.startswith("- [") or ligne.startswith("Voir aussi") or ligne.startswith("Pour ")
        if coupe:
            ferme()
            cle = d.group(1) if d else None
            tampon = [ligne] if d else []
        elif cle is not None:
            tampon.append(ligne)
    ferme()
    return blocs


def rend_plan(plan: dict, blocs: dict[str, str], selecteur: str) -> str:
    lignes: list[str] = []
    lignes.append("---")
    lignes.append(f"title: \"{plan['titre']}\"")
    if plan.get("sous_titre"):
        lignes.append(f"subtitle: \"{plan['sous_titre']}\"")
    lignes.append("format:")
    lignes.append("  html:")
    lignes.append("    include-in-header: ../accueil.html")
    lignes.append("---")
    lignes.append("")
    lignes.append(selecteur)
    lignes.append("")
    if plan.get("intro"):
        lignes.append(plan["intro"])
        lignes.append("")
    lignes.append("::: {.sommaire-parties}")
    lignes.append("")
    for partie in plan["parties"]:
        lignes.append(f"### {partie['titre']}")
        lignes.append("")
        if partie.get("chapo"):
            lignes.append(partie["chapo"])
            lignes.append("")
        for cle in partie.get("volumes", []):
            if cle not in blocs:
                sys.exit(f"parties.yml : volume « {cle} » absent de l'accueil.")
            lignes.append(blocs[cle])
            lignes.append("")
        for av in partie.get("a_venir", []):
            lignes.append(f"- {av}")
            lignes.append("")
        if partie.get("voir_aussi"):
            lignes.append(partie["voir_aussi"])
            lignes.append("")
    lignes.append(":::")
    lignes.append("")
    return "\n".join(lignes)


def construire_selecteur(vues: list):
    """Rend une fonction `courant -> markdown du sélecteur`, partagée par engendrer_plans et vues."""
    def pour(courant: str) -> str:
        items = []
        for v in vues:
            if v["id"] == courant:
                items.append(f"**{v['onglet']}**")
            else:
                items.append(f"[{v['onglet']}]({v['id']}.html)")
        return (
            "::: {.selecteur-plan}\n"
            "**Vues de l'ouvrage** (RFC 0001) — "
            + " · ".join(items)
            + "\n:::"
        )
    return pour


def main() -> int:
    conf = yaml.safe_load(PARTIES.read_text(encoding="utf-8"))
    plans = conf["plans"]
    blocs = blocs_de_volume()

    # Sélecteur commun à toutes les vues (parties.yml « vues »), l'actuelle en gras.
    vues = conf.get("vues") or [{"id": p["id"], "onglet": p["onglet"]} for p in plans]
    selecteur_pour = construire_selecteur(vues)

    for p in plans:
        sortie = FR / f"{p['id']}.qmd"
        sortie.write_text(rend_plan(p, blocs, selecteur_pour(p["id"])), encoding="utf-8")
        print(f"→ {sortie.relative_to(RACINE)}  ({len(p['parties'])} parties)")
    return 0


def verifier(cibles: list[Path], moteur) -> int:
    """Régénère `cibles` par `moteur`, compare à l'état précédent, restaure ; 1 si une page est périmée."""
    avant = {c: c.read_bytes() if c.exists() else None for c in cibles}
    try:
        moteur()
        perimees = [c for c in cibles if c.read_bytes() != avant[c]]
    finally:
        for c, b in avant.items():
            if b is not None:
                c.write_bytes(b)
    for c in perimees:
        print(f"périmée : {c.relative_to(RACINE)} (relancer le script qui l'engendre)")
    return 1 if perimees else 0


if __name__ == "__main__":
    if "--verifier" in sys.argv:
        conf = yaml.safe_load(PARTIES.read_text(encoding="utf-8"))
        raise SystemExit(verifier([FR / f"{p['id']}.qmd" for p in conf["plans"]], main))
    raise SystemExit(main())
