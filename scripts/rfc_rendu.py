#!/usr/bin/env python3
"""Rend la RFC 0001 en un document HTML autonome, à soumettre aux relecteurs.

    uv run python scripts/rfc_rendu.py

Réunit `0001-plan-de-l-ouvrage.md` et ses trois annexes engendrées (plan A par les
comptes, plan B thématique, opérations sans dispositif) en UN seul fichier, avec table
des matières et liens internes. Les renvois croisés `.md` deviennent des ancres internes ;
les renvois vers des `.qmd` du dépôt (non partagés) sont réduits à leur texte.

Sortie : rfc-rendu/rfc-0001.html (autonome, ressources embarquées) + la correspondance CSV
à côté. Dossier non versionné.
"""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
RFC = RACINE / "docs" / "rfc"
SORTIE = RACINE / "rfc-rendu"


def lire(nom: str) -> str:
    return (RFC / nom).read_text(encoding="utf-8")


def main() -> int:
    SORTIE.mkdir(exist_ok=True)

    principal = lire("0001-plan-de-l-ouvrage.md")

    # Renvois croisés vers les annexes -> ancres internes.
    principal = principal.replace("(plan-a-comptes.md)", "(#annexe-a--plan-a-par-les-comptes)")
    principal = principal.replace("(plan-b-thematique.md)", "(#annexe-b--plan-b-thematique)")
    principal = principal.replace(
        "(operations-sans-dispositif.md)", "(#annexe-c--operations-sans-dispositif)"
    )
    # La correspondance reste un fichier joint (trop volumineuse pour l'inclure).

    annexe_a = lire("plan-a-comptes.md")
    annexe_b = lire("plan-b-thematique.md")
    annexe_c = lire("operations-sans-dispositif.md")

    # On remplace le titre de niveau 1 de chaque annexe par un titre ancré.
    def recoiffe(texte: str, ancre: str, titre: str) -> str:
        corps = re.sub(r"\A#[^\n]*\n", "", texte, count=1)
        return f"# {titre} {{#{ancre}}}\n\n{corps}"

    annexe_a = recoiffe(annexe_a, "annexe-a--plan-a-par-les-comptes", "Annexe A — Plan A, par les comptes")
    annexe_b = recoiffe(annexe_b, "annexe-b--plan-b-thematique", "Annexe B — Plan B, thématique")
    annexe_c = recoiffe(annexe_c, "annexe-c--operations-sans-dispositif", "Annexe C — Opérations sans dispositif")

    combine = "\n\n\\newpage\n\n".join([principal, annexe_a, annexe_b, annexe_c])
    # Renvois vers des .qmd du dépôt (non partagés), dans le corps ET les annexes :
    # on garde le libellé, on retire le lien, pour n'avoir aucun lien mort dans le document soumis.
    combine = re.sub(r"\[([^\]]+)\]\([^)]*\.qmd[^)]*\)", r"\1", combine)
    (SORTIE / "rfc-0001.md").write_text(combine, encoding="utf-8")
    shutil.copy(RFC / "correspondance-plans.csv", SORTIE / "correspondance-plans.csv")

    css = """
    body{max-width:52rem;margin:2rem auto;padding:0 1.2rem;font:16px/1.6 -apple-system,
    BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1a1a1a}
    h1{border-bottom:3px solid #333;padding-bottom:.3rem;margin-top:2.5rem}
    h2{border-bottom:1px solid #ccc;padding-bottom:.2rem;margin-top:2rem}
    table{border-collapse:collapse;margin:1rem 0;font-size:.95em}
    th,td{border:1px solid #bbb;padding:.3rem .6rem;text-align:left;vertical-align:top}
    th{background:#f0f0f0}
    code{background:#f4f4f4;padding:.1rem .3rem;border-radius:3px}
    a{color:#0b5} nav#TOC{background:#fafafa;border:1px solid #ddd;padding:1rem 1.5rem;border-radius:6px}
    """
    (SORTIE / "style.css").write_text(css, encoding="utf-8")

    cmd = [
        "pandoc", str(SORTIE / "rfc-0001.md"),
        "--standalone", "--embed-resources",
        "--toc", "--toc-depth=2",
        "--metadata", "title=RFC 0001 — Le plan de l'ouvrage",
        "--metadata", "lang=fr",
        "-c", str(SORTIE / "style.css"),
        "-o", str(SORTIE / "rfc-0001.html"),
    ]
    subprocess.run(cmd, check=True)
    (SORTIE / "rfc-0001.md").unlink()
    print(f"→ {SORTIE / 'rfc-0001.html'}")
    print(f"→ {SORTIE / 'correspondance-plans.csv'} (jointe)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
