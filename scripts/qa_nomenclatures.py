#!/usr/bin/env python3
"""Sonde QA — ruptures de nomenclature dans les comptes de l'INS (par base, par opération).

    uv run python scripts/qa_nomenclatures.py

Le rattachement d'un libellé de l'INS à une opération (colonne `operation`) et à un code SCN
(colonne `code_scn2008`) est fait à la main ou par règle dans l'entrepôt. Si le libellé imprimé
change d'une année ou d'une édition à l'autre, l'opération peut cacher un changement de contenu
(« Aides à l'investissement » devenues « Subventions d'investissement »). Cette sonde liste,
pour chaque base, chaque opération à libellés multiples avec ses années, et classe le
changement : `typographie` (casse, ponctuation, coupure de mot, ajout de « (-) » ou « à recevoir ») ou
`à examiner` (mots différents). Elle n'affirme rien sur le contenu : elle désigne ce qu'un
comptable doit relire.

Sortie : precis/fr/_dev/qa-nomenclatures.csv.
"""
from __future__ import annotations

import csv
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CACHE = RACINE / "precis" / "_seriescache"
DEV = RACINE / "precis" / "fr" / "_dev"
FICHIERS = {"2015": "cnat-secteurs.csv", "1997": "cnat-secteurs-base1997.csv", "1983": "cnat-secteurs-base1983.csv"}
MOTS_VIDES = {"a", "recevoir", "payer", "payee", "payees", "recues", "recu", "verse", "versee", "de", "du", "des", "la", "le", "les", "l", "d", "et", "sur"}


def noyau(lib: str) -> str:
    """Forme comparable : sans accents, casse, ponctuation, coupure de mot ni mots vides."""
    s = lib.lower().replace("\u2019", "'").replace("- ", "").rstrip("-")
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    mots = [m for m in re.findall(r"[a-z0-9]+", s) if m not in MOTS_VIDES]
    return " ".join(sorted(mots))


def tronque_de(a: str, b: str) -> bool:
    """a est un libellé coupé en fin de ligne (« …patri- ») dont b est la forme complète."""
    if not a.rstrip().endswith("-"):
        return False
    def simple(x):
        x = unicodedata.normalize("NFD", x.lower().replace("\u2019", "'").rstrip("- "))
        return "".join(c for c in x if unicodedata.category(c) != "Mn")
    return simple(b).startswith(simple(a))


def analyser(base: str):
    lignes = list(csv.DictReader((CACHE / FICHIERS[base]).open(encoding="utf-8")))
    par = defaultdict(lambda: defaultdict(set))
    code = {}
    for l in lignes:
        if l.get("code_scn2008"):
            par[l["operation"]][l["libelle_ins"]].add(int(l["annee"]))
            code[l["operation"]] = l["code_scn2008"]
    out = []
    for o, libs in sorted(par.items()):
        if len(libs) < 2:
            continue
        libs = {x: a for x, a in libs.items() if not any(tronque_de(x, y) for y in libs if y != x)}
        if len(libs) < 2:
            continue
        noyaux = {noyau(x) for x in libs}
        classe = "typographie" if len(noyaux) == 1 else "à examiner"
        for lib, ans in sorted(libs.items(), key=lambda kv: min(kv[1])):
            out.append([base, o, code[o], classe, lib, min(ans), max(ans)])
    return out


def main() -> int:
    rows = []
    for b in FICHIERS:
        rows += analyser(b)
    with (DEV / "qa-nomenclatures.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["base", "operation", "code_scn2008", "changement", "libelle_ins", "premiere_annee", "derniere_annee"])
        w.writerows(rows)
    for b in FICHIERS:
        ops = {(r[1], r[3]) for r in rows if r[0] == b}
        ex = sorted(o for o, c in ops if c == "à examiner")
        print(f"base {b} : {len({o for o, _ in ops})} opérations à libellés multiples, dont {len(ex)} à examiner")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
