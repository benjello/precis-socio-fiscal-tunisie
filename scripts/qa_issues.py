#!/usr/bin/env python3
"""Une issue GitHub par question ouverte pour le comptable national.

Usage :
  uv run scripts/qa_issues.py            # simulation : liste ce qui serait créé
  uv run scripts/qa_issues.py --creer    # crée les issues manquantes et écrit la correspondance

La correspondance QC → numéro d'issue est tenue dans `precis/fr/_dev/qa-questions-issues.csv`
(ajout seul). Une question déjà présente dans ce fichier n'est jamais recréée.
Le dépôt est public : le corps de l'issue reprend la question, ce qui est établi et l'effet
de la réponse, rien d'autre.
"""
from __future__ import annotations

import csv
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import qa_questions_html as q  # noqa: E402

RACINE = q.RACINE
CORRESP = RACINE / "precis" / "fr" / "_dev" / "qa-questions-issues.csv"
THEMES = {"A": "Lecture de l'attendu", "B": "Nomenclature", "C": "Cotisations et prestations sociales",
          "D": "Fiscalité", "E": "Propriété, subventions, capital", "F": "Opérations extérieures",
          "G": "Pour mémoire", "H": "Passage du budget aux comptes des APU"}
PRIO = {"1": "bloque la reconstruction", "2": "change un chiffre", "3": "précision"}


def deja() -> dict[str, str]:
    if not CORRESP.exists():
        return {}
    return {r["id"]: r["issue"] for r in csv.DictReader(CORRESP.open(encoding="utf-8"))}


def corps(x: dict) -> str:
    question = re.sub(r" \(A\d+\)", "", x["question"])
    return (f"**{x['id']}** — priorité {x['prio']} ({PRIO.get(str(x['prio']), '')}).\n\n"
            f"{question}\n\n"
            f"**Déjà établi.** {x['reponse']}\n\n"
            f"**Ce que la réponse change.** {x['effet']}\n\n"
            "Répondre en commentaire, avec la source de la réponse (document, édition, page ou paragraphe).\n")


def sh(*a: str) -> str:
    return subprocess.run(a, cwd=RACINE, capture_output=True, text=True, check=True).stdout.strip()


def main() -> int:
    creer = "--creer" in sys.argv
    bad = q.verifier()
    if bad:
        print("\n".join(bad))
        return 1
    ouv = [x for x in q.fusion() if x["dest"] != "Réglée"]
    fait = deja()
    nouveau = not CORRESP.exists()
    for x in ouv:
        if x["id"] in fait:
            continue
        lettre = x["theme"][0]
        titre = f"{x['id']} — " + re.sub(r" \(A\d+\)", "", x["question"])
        titre = titre if len(titre) <= 110 else titre[:107].rstrip() + "…"
        labels = ["question-comptable", f"theme-{lettre}", f"priorite-{x['prio']}"]
        if not creer:
            print(f"[simulation] {titre}  {labels}")
            continue
        for lab, desc in [(labels[0], "Question pour le comptable national"),
                          (labels[1], f"Thème {lettre} : {THEMES.get(lettre, '')}"),
                          (labels[2], f"Priorité {x['prio']} : {PRIO.get(str(x['prio']), '')}")]:
            subprocess.run(["gh", "label", "create", lab, "--description", desc, "--color", "0b5cad"],
                           cwd=RACINE, capture_output=True)
        url = sh("gh", "issue", "create", "--title", titre, "--body", corps(x),
                 *sum((["--label", l] for l in labels), []))
        num = url.rstrip("/").split("/")[-1]
        with CORRESP.open("a", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            if nouveau:
                w.writerow(["id", "issue", "url"])
                nouveau = False
            w.writerow([x["id"], num, url])
        print(f"{x['id']} → #{num}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
