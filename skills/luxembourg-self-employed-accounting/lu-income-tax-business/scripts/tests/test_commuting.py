#!/usr/bin/env python3
# Copyright 2026 BravoLisa (https://bravolisa.lu) – https://github.com/bravolisa/luxembourg-self-employed-accounting-skill
# SPDX-License-Identifier: Apache-2.0
"""Regression test for commuting_deduction.py (hand-calculated cases; figures from tool-figures.json).

Usage: python scripts/tests/test_commuting.py   (exit code 1 when a case fails)

The pairs below were read by eye in the Mémorial (annex of the ministerial regulation of 6 March 2023,
Mémorial A n° 125): Echternach – Rosport-Mompach 6, Luxembourg – Esch-sur-Alzette 16,
Groussbus-Wal – Waldbillig 23, Differdange – Pétange 4; Luxembourg – Clervaux is not printed.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import commuting_deduction as cd  # noqa: E402
from commuting_deduction import by_communes, commuting_deduction  # noqa: E402

results = []


def check(name, ok, detail=""):
    results.append((bool(ok), name, detail))


# units, year, expected deduction – 2025 and 2026: (units - 4) x €99, at most 26 counted units = €2,574
for units, year, want in [(18, 2025, 1386), (4, 2025, 0), (2, 2025, 0), (30, 2025, 2574), (45, 2025, 2574), (10.5, 2026, 643.5)]:
    got = commuting_deduction(units, year)["deduction_eur"]
    check(f"{units} units in {year}: {want}", abs(got - want) < 0.005, f"got {got}")
try:
    commuting_deduction(10, 2019)
    check("an unknown year stops", False)
except SystemExit:
    check("an unknown year stops", True)

# the table itself: 100 communes, 3,002 pairs under 30 units, each printed once here
rows = list(csv.DictReader(cd.UNITS_SOURCE.open(encoding="utf-8", newline="")))
names = {r["commune_a"] for r in rows} | {r["commune_b"] for r in rows}
values = [int(r["units"]) for r in rows]
check("table: 3,002 pairs", len(rows) == 3002, str(len(rows)))
check("table: 100 communes", len(names) == 100, str(len(names)))
check("table: units from 2 to 29", min(values) == 2 and max(values) == 29, f"{min(values)}–{max(values)}")
check("table: no pair twice, no commune with itself",
      len({frozenset((r["commune_a"], r["commune_b"])) for r in rows}) == 3002 and all(r["commune_a"] != r["commune_b"] for r in rows))

# pairs: (home, work, units as printed or None, counted units, deduction)
for home, work, units, counted, want in [
        ("Echternach", "Rosport-Mompach", 6, 2, 198),          # (6 - 4) x 99
        ("Rosport-Mompach", "Echternach", 6, 2, 198),          # the same pair, other direction
        ("Luxembourg", "Esch-sur-Alzette", 16, 12, 1188),      # (16 - 4) x 99
        ("Differdange", "Pétange", 4, 0, 0),                   # 4 units: nothing counted
        ("luxembourg", "esch sur alzette", 16, 12, 1188),      # spelling without capitals and hyphens
        ("Grosbous-Wahl", "Waldbillig", 23, 19, 1881),         # other spelling of Groussbus-Wal; (23 - 4) x 99
        ("Luxembourg", "Clervaux", None, 26, 2574),            # not in the annex: 26 units x 99
        ("Mersch", "Mersch", 0, 0, 0)]:                        # same commune
    got = by_communes(home, work, 2025)
    check(f"{home} – {work}: {counted} counted units, {want}",
          got["units"] == units and got["counted_units"] == counted and abs(got["deduction_eur"] - want) < 0.005, str(got))
for bad in ("Remerschen", "Trier", "Wahl", "Mompach"):  # a locality, a place abroad, two communes merged away
    try:
        by_communes("Luxembourg", bad, 2025)
        check(f"'{bad}' is not a commune of the table: stops", False)
    except SystemExit:
        check(f"'{bad}' is not a commune of the table: stops", True)
try:
    by_communes("Luxembourg", "Wahl", 2025)
except SystemExit as e:
    check("a merged commune's old name points to the new commune", "Groussbus-Wal" in str(e), str(e))
try:
    commuting_deduction(float("nan"), 2025)
    check("units that are not a number stop", False)
except SystemExit:
    check("units that are not a number stop", True)
try:
    by_communes("Luxembourg", "Mersch", 2022)
    check("the table does not apply before 2023", False)
except SystemExit:
    check("the table does not apply before 2023", True)

for ok, name, detail in results:
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok or not detail else f" – {detail}"))
failed = sum(not ok for ok, _, _ in results)
print(f"\n{len(results) - failed} passed, {failed} failed, 0 skipped")
sys.exit(1 if failed else 0)
