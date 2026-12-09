#!/usr/bin/env python3
# Copyright 2026 BravoLisa (https://bravolisa.lu) – https://github.com/bravolisa/luxembourg-self-employed-accounting-skill
# SPDX-License-Identifier: Apache-2.0
"""Luxembourg flat commuting deduction (frais de déplacement) for one tax year.

Rule (Forms 112/152, 2025-2026): units x EUR 99, the first 4 units are not counted,
the deduction is capped at EUR 2,574 (26 counted units). Units are the official
distance units between the seat of the home commune and that of the work commune
(straight line), not road km.

Usage:
    python commuting_deduction.py --units 18
    python commuting_deduction.py --home-commune Echternach --work-commune Rosport-Mompach

With two communes the units are looked up in the official table (annex of the ministerial
regulation of 6 March 2023, in force from tax year 2023; lu-tax-core/data/commuting-units-from-2023.csv,
names as printed in the Memorial). The table lists a pair only when it is under 30 units:
a pair of two Luxembourg communes that is not in it counts for 26 units, the maximum
(art. 2 of the ministerial regulation of 6 February 2012). Home and work in the same commune:
no distance between two commune seats, so no deduction (our reading; the table has no entry).
A home or a place of work abroad is not in the table: work it out by hand (car-and-travel.md).

Prints JSON with the working. "counted_units" is the figure for the units box of Forms 112 and 152:
the PDF multiplies that box by EUR 99 without taking 4 off. The script does not decide whether the
trip is commuting (home -> fixed place of business) or a business trip; that is a legal question.
Part-year activity, mid-year moves and the rule that the deduction may not create or increase a
loss are not handled: check the year's rules.

The figures per tax year come from lu-tax-core/data/tool-figures.json (keys commuting_*), which
the year files own; add a year there only after checking that year's forms.
"""
import argparse
import csv
import difflib
import json
import math
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "lu-tax-core" / "data"
FIGURES_SOURCE = DATA / "tool-figures.json"
UNITS_SOURCE = DATA / "commuting-units-from-2023.csv"
UNITS_FROM_YEAR = 2023
# Other spellings people use for a name the table prints differently.
# Communes that no longer exist: the merged commune has one seat and one line in the table.
FORMER = {"grosbous": "Groussbus-Wal", "wahl": "Groussbus-Wal", "bous": "Bous-Waldbredimus", "waldbredimus": "Bous-Waldbredimus",
          "rosport": "Rosport-Mompach", "mompach": "Rosport-Mompach", "hobscheid": "Habscht", "septfontaines": "Habscht",
          "boevange sur attert": "Helperknapp", "tuntange": "Helperknapp", "erpeldange": "Erpeldange-sur-Sûre"}
ALIASES = {"grosbous wahl": "Groussbus-Wal", "redange": "Redange/Attert", "redange sur attert": "Redange/Attert",
           "luxembourg ville": "Luxembourg", "ville de luxembourg": "Luxembourg"}


def params(year: int) -> dict:
    years = json.loads(FIGURES_SOURCE.read_text(encoding="utf-8"))["years"]
    if str(year) not in years:
        raise SystemExit(f"No parameters for tax year {year}; known years: {sorted(years)}")
    f = {k: v["value"] for k, v in years[str(year)].items()}
    return {"eur_per_unit": f["commuting_eur_per_unit"], "free_units": f["commuting_free_units"],
            "max_counted_units": f["commuting_max_counted_units"], "cap_eur": f["commuting_cap"]}


def commuting_deduction(units: float, year: int = 2025) -> dict:
    if not math.isfinite(units) or units < 0:
        raise SystemExit("units must be a number >= 0")
    p = params(year)
    counted = max(0, min(units - p["free_units"], p["max_counted_units"]))
    full_year = round(counted * p["eur_per_unit"], 2)
    amount = min(full_year, p["cap_eur"])
    return {
        "tax_year": year,
        "units": units,
        "counted_units": counted,
        "eur_per_unit": p["eur_per_unit"],
        "deduction_eur": amount,
        "working": f"max(0, min({units} - {p['free_units']}, {p['max_counted_units']})) x {p['eur_per_unit']} = {amount}",
    }


def _key(name: str) -> str:
    text = unicodedata.normalize("NFD", name.replace("’", "'").lower())
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return " ".join("".join(c if c.isalnum() else " " for c in text).split())


def table() -> tuple:
    """(names as printed by key, units by unordered pair of printed names)."""
    names, units = {}, {}
    with UNITS_SOURCE.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            a, b = row["commune_a"], row["commune_b"]
            names[_key(a)], names[_key(b)] = a, b
            units[frozenset((a, b))] = int(row["units"])
    return names, units


def commune(name: str, names: dict) -> str:
    key = _key(name)
    if key in names:
        return names[key]
    if key in ALIASES:
        return ALIASES[key]
    if key in FORMER:
        raise SystemExit(f"'{name}' is not a commune of the table: it is now (part of) the commune {FORMER[key]} – give that name")
    close = difflib.get_close_matches(key, list(names), n=4, cutoff=0.6)
    hint = "; close names: " + ", ".join(names[c] for c in close) if close else ""
    raise SystemExit(f"'{name}' is not a commune of the table (100 Luxembourg communes, names as printed in the Memorial){hint}. "
                     "Give the commune, not the locality; a place abroad is not in the table.")


def by_communes(home: str, work: str, year: int = 2025) -> dict:
    if year < UNITS_FROM_YEAR:
        raise SystemExit(f"the units table applies from tax year {UNITS_FROM_YEAR}")
    p = params(year)
    names, units = table()
    a, b = commune(home, names), commune(work, names)
    if a == b:
        out = commuting_deduction(0, year)
        out["basis"] = "home and work in the same commune: no distance between two commune seats, no deduction (a reading - the table has no entry)"
    elif frozenset((a, b)) in units:
        out = commuting_deduction(units[frozenset((a, b))], year)
        out["basis"] = "units printed in the annex of the ministerial regulation of 6 March 2023"
    else:
        counted = p["max_counted_units"]
        out = {"tax_year": year, "units": None, "counted_units": counted, "eur_per_unit": p["eur_per_unit"],
               "deduction_eur": min(round(counted * p["eur_per_unit"], 2), p["cap_eur"]),
               "working": f"pair not in the annex -> {counted} units x {p['eur_per_unit']}",
               "basis": "pair not in the annex (30 units or more): counted for 26 units, art. 2 of the ministerial regulation of 6 February 2012"}
    out["home_commune"], out["work_commune"] = a, b
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--units", type=float, help="official distance units home -> work")
    ap.add_argument("--home-commune", help="commune of the home, as in the official table")
    ap.add_argument("--work-commune", help="commune of the place of work, as in the official table")
    ap.add_argument("--year", type=int, default=2025)
    a = ap.parse_args()
    communes = a.home_commune is not None or a.work_commune is not None
    if communes == (a.units is not None) or (communes and not (a.home_commune and a.work_commune)):
        raise SystemExit("give either --units, or both --home-commune and --work-commune")
    result = by_communes(a.home_commune, a.work_commune, a.year) if communes else commuting_deduction(a.units, a.year)
    print(json.dumps(result, indent=2, ensure_ascii=False))
