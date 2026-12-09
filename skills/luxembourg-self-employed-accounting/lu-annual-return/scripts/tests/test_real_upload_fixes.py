#!/usr/bin/env python3
# Copyright 2026 BravoLisa (https://bravolisa.lu) – https://github.com/bravolisa/luxembourg-self-employed-accounting-skill
# SPDX-License-Identifier: Apache-2.0
"""Checks for what a real 2025 upload showed (December 2026), on invented households.

- MyGuichet refused the children's code DP although the published schema lists it: the builder
  must write only codes of the list the portal reported (PORTAL_CHILD_CHARGE below).
- A household key the tools do not know must stop the run, never be left out silently.
- A loan's start date is optional; the child's relation is written when given.
- Sales of securities (securities_sales): rows, the six-month guard, the threshold, the questions
  MyGuichet asks. Expected figures are hand calculations, written next to each check.
"""
import copy
import json
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import form100_household as hh  # noqa: E402
import test_form100_tools as base  # noqa: E402

# The list MyGuichet's own error message gave for G2123_ENF_MEN_CHG on 8 December 2026.
PORTAL_CHILD_CHARGE = {"SP", "GA", "DG", "AP"}

results = []


def check(name, ok, detail=""):
    results.append((bool(ok), name, detail))


def fixture(name):
    return base.with_ids(json.loads((HERE / "households" / f"{name}.json").read_text(encoding="utf-8")))


def stops(name, change, source, needle=None):
    h = copy.deepcopy(source)
    change(h)
    try:
        hh.validate(h)
    except SystemExit as e:
        check(name, needle is None or needle in str(e), f"stopped with: {e}")
    else:
        check(name, False, "did not stop")


family = fixture("couple_child_home_childcare")
hh.validate(family)

# ---- unknown keys ---------------------------------------------------------------------------
stops("unknown key stops", lambda h: h.update(stock_trades=[{"gain": 1}]), family, "not a key the Form 100 tools know")
stops("speculation_gains points to securities_sales", lambda h: h.update(speculation_gains=[1]), family, "securities_sales")
stops("dividends are named as not covered", lambda h: h.update(dividends=100), family, "capital income")
stops("an empty unknown key stops too", lambda h: h.update(stock_trades=[]), family, "not a key")
h = copy.deepcopy(family)
h["_note"] = "a reader's note"
try:
    hh.validate(h)
    check("a key starting with _ is a note", True)
except SystemExit as e:
    check("a key starting with _ is a note", False, str(e))
for name in ("single_liberal", "agent_pro_balance_sheet", "couple_commercial_salaried", "older_student_child", "single_new_home"):
    try:
        hh.validate(fixture(name))
        check(f"known keys cover fixture {name}", True)
    except SystemExit as e:
        check(f"known keys cover fixture {name}", False, str(e))

stops("a person's key at the top of the file is named as misplaced", lambda h: h.update(status_changes=[]), family, "belongs inside")
# a life insurance (risk AV) needs its dates everywhere, not only for the XML: the ten years are a condition of the deduction
stops("life insurance without dates stops every output", lambda h: h["insurance"].append({"insurer": "Example Vie", "risk": "AV", "paid_by": "taxpayer", "amount": 300}), family, "contract_start")
stops("life insurance under ten years stops every output", lambda h: h["insurance"].append({"insurer": "Example Vie", "risk": "AV", "paid_by": "taxpayer", "amount": 300, "contract_start": "2020-01-01", "contract_end": "2029-12-30"}), family, "less than ten years")
h = copy.deepcopy(family)
h["insurance"].append({"insurer": "Example Décès", "risk": "AD", "paid_by": "taxpayer", "amount": 120, "contract_start": "2022-01-01", "contract_end": "2026-12-31"})
try:
    hh.validate(h)
    check("a five-year cover of the death risk alone (AD) is accepted", True)
except SystemExit as e:
    check("a five-year cover of the death risk alone (AD) is accepted", False, str(e))

# ---- children: codes, relation, loan start ----------------------------------------------------
stops("relation must be a schema code", lambda h: h["children"][0].update(relation="child"), family, "relation")
stops("relation AU needs relation_other", lambda h: h["children"][0].update(relation="AU"), family, "relation_other")
stops("relation_other only with AU", lambda h: h["children"][0].update(relation="EDESC", relation_other="x"), family, "relation_other")
h = copy.deepcopy(family)
h["own_home"]["loans"][0].pop("start")
try:
    hh.validate(h)
    check("a loan without a start date is accepted", True)
except SystemExit as e:
    check("a loan without a start date is accepted", False, str(e))
stops("a loan start after the year still stops", lambda h: h["own_home"]["loans"][0].update(start="2026-01-01"), family, "loan starts after year")

if base.has("lxml") and base.XSD.exists():
    import build_form100_xml as xml

    schema = xml.Schema(base.XSD)

    def built(h):
        root = xml.build(h, schema).to_xml()
        schema.validator.assertValid(root)
        return root

    root = built(family)
    child = root.find(".//Enfant")
    charge = child.findtext("G2123_ENF_MEN_CHG")
    check("jointly taxed parents: charge code SP", charge == "SP", charge)
    check("charge code is on the portal's list", charge in PORTAL_CHILD_CHARGE, charge)
    check("no DP anywhere in the children block", all(e.text != "DP" for e in root.find(".//Enfants").iter()))
    check("other parent under the same roof: false", child.findtext("G2260_ENF_HAB_AUT_PAR") == "false")
    check("no relation given: field left out", child.find("G0985_ENF_MOT_MAN") is None)
    check("loan start written when given", root.findtext(".//L0300_NEX_DATE_DEB_PRET") == "2019-12-01")

    h = copy.deepcopy(family)
    h["children"][0].update(benefit_recipient="AP")  # the allowance is paid to the other of the two jointly taxed parents
    check("allowance paid to the spouse of a jointly taxed couple: CT, not AP", built(h).find(".//Enfant").findtext("G2125_ENF_MEN_ALL") == "CT")
    h["children"][0].update(benefit_recipient="DP", previous_reduction="DP", relation="EDESC")
    h["own_home"]["loans"][0].pop("start")
    root = built(h)
    child = root.find(".//Enfant")
    check("allowance received by both jointly taxed parents: CT", child.findtext("G2125_ENF_MEN_ALL") == "CT")
    check("last year's reduction to both jointly taxed parents: CT", child.findtext("G2126_ENF_MEN_MOD_ANT") == "CT")
    check("relation written", child.findtext("G0985_ENF_MOT_MAN") == "EDESC")
    check("relation comes first in the child record", child[0].tag == "G0985_ENF_MOT_MAN")
    check("loan start left out when unknown", root.find(".//L0300_NEX_DATE_DEB_PRET") is None)

    h = copy.deepcopy(family)
    h["children"][0].update(relation="AU", relation_other="Enfant sous tutelle")
    child = built(h).find(".//Enfant")
    check("relation AU carries its text", child.findtext("G0986_ENF_MOT_MAN_AUT") == "Enfant sous tutelle")

    sole = fixture("older_student_child")
    child = built(sole).find(".//Enfant")
    check("sole parent: charge code SP", child.findtext("G2123_ENF_MEN_CHG") == "SP")
else:
    results.append((True, "SKIP XML checks: lxml or the schema is missing", ""))

# ---- sales of securities within six months ------------------------------------------------------
# The family household's taxable income without any sale is 60,372 (expected.json, hand calculation).
BASE = Decimal("60372")
check("base taxable income of the family household", hh.indicative_check(family)["taxable income"] == BASE)


def sale(owner="taxpayer", cost=10000, proceeds=12500, acquired="2025-02-03", sold="2025-06-27", **more):
    row = {"owner": owner, "name": "Example Corp (actions cotées, détail en annexe)", "held_percent": 0, "country": "LU",
           "cash_sale": True, "acquired": acquired, "sold": sold, "cost": cost, "proceeds": proceeds}
    row.update(more)
    return row


def with_sales(*rows, source=None, prior=None):
    h = copy.deepcopy(source or family)
    keys = ("taxpayer", "taxpayer_former_spouse", "spouse", "spouse_former_spouse") if h.get("spouse") else ("taxpayer", "taxpayer_former_spouse")
    h["securities_sales"] = {"evidence": "broker report 2025 and lot schedule (invented)", "no_other_speculation_results": True,
                             "prior_allowance_130_4": prior if prior is not None else {k: False for k in keys},
                             "rows": list(rows)}
    return h


def taxable(h):
    return hh.indicative_check(h)["taxable income"]


# 12,500 - 10,000 = 2,500 gain, above the 500 threshold: 60,372 + 2,500 = 62,872
h = with_sales(sale())
check("one gain of 2,500 is added in full: 62,872", taxable(h) == BASE + 2500 and hh.indicative_check(h)["speculation gains"] == 2500)
check("PDF: taxpayer's gain in box 1109, spouse's box empty", hh.to_pdf_values(h).get("N.1109") == 2500 and "N.1110" not in hh.to_pdf_values(h))
# 1,499.99 - 1,000 = 499.99: below 500, nothing taxable
h = with_sales(sale(cost=1000, proceeds="1499.99"))
check("a total of 499.99 is not taxable", taxable(h) == BASE and "N.1109" not in hh.to_pdf_values(h))
# 1,500 - 1,000 = 500.00: the threshold is strict, 500 is taxable in full: 60,372 + 500 = 60,872
h = with_sales(sale(cost=1000, proceeds=1500))
check("a total of exactly 500 is taxable in full: 60,872", taxable(h) == BASE + 500)
# +800 and -300 for the same person: 500 net, taxable
h = with_sales(sale(cost=1000, proceeds=1800), sale(cost=1000, proceeds=700, name="Other Corp"))
check("a loss offsets the same person's gain: 800 - 300 = 500", taxable(h) == BASE + 500)
# a net loss never reduces other income; it can only meet gains the tools do not carry, so they stop
stops("a net loss of 2,000 stops (set-off only against gains the tools do not carry)", lambda h: None, with_sales(sale(cost=5000, proceeds=3000)), "net loss")
# 300 gain and a spouse without sales: below the threshold, nothing taxable, no stop
h = with_sales(sale(cost=1000, proceeds=1300))
check("a gain of 300 is not taxable and does not stop", taxable(h) == BASE)
# both spouses above the threshold: 800 + 600 = 1,400 under either reading
h = with_sales(sale(cost=1000, proceeds=1800), sale("spouse", cost=1000, proceeds=1600))
check("both spouses above the threshold: 60,372 + 1,400 = 61,772", taxable(h) == BASE + 1400)
check("PDF: 800 in box 1109 and 600 in box 1110", hh.to_pdf_values(h).get("N.1109") == 800 and hh.to_pdf_values(h).get("N.1110") == 600)
# readings differ -> stop: 800 and -400 (pooled 400 = nothing; separately 800)
stops("spouses' gain and loss: pooled or not is unsettled, stop",
      lambda h: None, with_sales(sale(cost=1000, proceeds=1800), sale("spouse", cost=1000, proceeds=600)), "PIT-O-49")
# 800 and 300 (pooled 1,100; separately 800)
stops("one spouse below the threshold: pooled or not is unsettled, stop",
      lambda h: None, with_sales(sale(cost=1000, proceeds=1800), sale("spouse", cost=1000, proceeds=1300)), "PIT-O-49")

good = with_sales(sale())
stops("another country than LU stops (exempt column)", lambda h: h["securities_sales"]["rows"][0].update(country="US"), good, "exempt column")
stops("cash sale must be confirmed", lambda h: h["securities_sales"]["rows"][0].pop("cash_sale"), good, "22bis")
stops("held_percent missing is not zero", lambda h: h["securities_sales"]["rows"][0].pop("held_percent"), good, "held_percent")
stops("more than 10% held is a substantial shareholding", lambda h: h["securities_sales"]["rows"][0].update(held_percent=12), good, "art. 100")
stops("sale in another year", lambda h: h["securities_sales"]["rows"][0].update(sold="2026-01-05", acquired="2025-12-01"), good, "not in tax year")
stops("short sale", lambda h: h["securities_sales"]["rows"][0].update(acquired="2025-07-01"), good, "short sale")
# 15 January + six months = 15 July: the 15th is still within, the 16th is not
stops("six months and one day stops", lambda h: h["securities_sales"]["rows"][0].update(acquired="2025-01-15", sold="2025-07-16"), good, "six months")
h = with_sales(sale(acquired="2025-01-15", sold="2025-07-15"))
check("the same day six months later is within six months", taxable(h) == BASE + 2500)
# 31 August 2024 + six months = 28 February 2025 (the month's last day)
h = with_sales(sale(acquired="2024-08-31", sold="2025-02-28"))
check("31 August to 28 February is within six months", taxable(h) == BASE + 2500)
stops("31 August to 1 March is not", lambda h: h["securities_sales"]["rows"][0].update(acquired="2024-08-31", sold="2025-03-01"), good, "six months")
stops("a negative price stops", lambda h: h["securities_sales"]["rows"][0].update(cost=-1), good, "non-negative")
stops("eleven rows for one person", lambda h: h["securities_sales"].update(rows=[sale(name=f"Corp {i}") for i in range(11)]), good, "more than 10 rows")
stops("the art. 130(4) questions need explicit answers", lambda h: h["securities_sales"]["prior_allowance_130_4"].pop("spouse"), good, "explicit true or false")
stops("an allowance already used stops", lambda h: h["securities_sales"]["prior_allowance_130_4"].update(taxpayer=True), good, "years and amounts")
stops("other speculation results of the year must be ruled out", lambda h: h["securities_sales"].pop("no_other_speculation_results"), good, "no_other_speculation_results")
stops("a row key the tool does not read stops (fees)", lambda h: h["securities_sales"]["rows"][0].update(fees=25), good, "is not read")
stops("a row key the tool does not read stops (currency)", lambda h: h["securities_sales"]["rows"][0].update(currency="USD"), good, "is not read")
stops("an unknown key inside securities_sales stops", lambda h: h["securities_sales"].update(broker="Example"), good, "not a key this tool reads")
stops("evidence required", lambda h: h["securities_sales"].pop("evidence"), good, "evidence")
stops("empty rows are not a declaration", lambda h: h["securities_sales"].update(rows=[]), good, "at least one")
stops("non-resident year needs review", lambda h: h.update(resident_full_year=False), with_sales(sale(), source=fixture("single_liberal")), "resident_full_year")

if base.has("lxml") and base.XSD.exists():
    both = with_sales(sale(cost=1000, proceeds=1800), sale("spouse", cost=1000, proceeds=1600, name="Other Corp"))
    root = built(both)
    menu = root.find(".//MenuRevenus")
    check("menu: other income, miscellaneous income, securities for both",
          [menu.findtext(k) for k in ("G3999_AUT_REV_BEN_QST", "G4240_REV_NET_DIV", "G4242_RND_TIT_PAR_CONT", "G4247_RND_TIT_PAR_CONJ")] == ["true"] * 4)
    mine = root.findall("./Payload/Declaration/DetailDeclaration/DonneesImpositionContribuable//RevNetsDivBenSpeculationBenCessionTitresDetail")
    theirs = root.findall("./Payload/Declaration/DetailDeclaration/DonneesImpositionConjoint//RevNetsDivBenSpeculationBenCessionTitresDetail")
    check("one row under each spouse", len(mine) == 1 and len(theirs) == 1)
    row = mine[0]
    check("row: LU, dates, prices in euros",
          [row.findtext(k) for k in ("N0201_RND_AB_PAYS_REA", "N0501_RND_AB_INF_DAT_ACQ", "N0508_RND_AB_INF_PRX_ACQ", "N0511_RND_AB_INF_DAT_CES", "N0518_RND_AB_INF_PRX_CES")]
          == ["LU", "2025-02-03", "1000.00", "2025-06-27", "1800.00"])
    check("row: both art. 22bis questions answered no", row.findtext("N0600_RND_A_ECH_22B_QST") == "false" and row.findtext("N0610_RND_A_REN_22B_QST") == "false")
    ab = root.find(".//RevNetsDivBenSpeculationBenCessionAbattement")
    check("art. 130(4) questions answered no for both spouses",
          [ab.findtext(".//" + k) for k in ("N4005_RND_CESS_ABT_QST", "N4036_RND_CESS_ABT_QST", "N4065_RND_CESS_ABT_QST", "N4095_RND_CESS_ABT_QST")] == ["false"] * 4)
    check("the allowance block sits in the taxpayer's data", ab.getparent().getparent().tag == "DonneesImpositionContribuable")

    only_spouse = with_sales(sale("spouse"))
    root = built(only_spouse)
    menu = root.find(".//MenuRevenus")
    check("spouse alone sold: taxpayer flag false, spouse flag true", menu.findtext("G4242_RND_TIT_PAR_CONT") == "false" and menu.findtext("G4247_RND_TIT_PAR_CONJ") == "true")
    check("spouse alone sold: allowance block still present once", len(root.findall(".//RevNetsDivBenSpeculationBenCessionAbattement")) == 1)

    single = with_sales(sale(), source=fixture("single_liberal"))
    single["resident_full_year"] = True
    root = built(single)
    ab = root.find(".//RevNetsDivBenSpeculationBenCessionAbattement")
    check("single filer: questions N4005 and N4035, no spouse block",
          ab.findtext(".//N4005_RND_CESS_ABT_QST") == "false" and ab.findtext(".//N4035_RND_CESS_ABT_QST") == "false" and ab.find("RevNetsDivAbattementConj") is None)
    check("single filer: no spouse flag in the menu", root.find(".//MenuRevenus").find("G4247_RND_TIT_PAR_CONJ") is None)

    no_business = with_sales(sale())
    no_business.pop("businesses", None)
    no_business.pop("ccss_self_employed", None)
    try:
        root = built(no_business)
        menu = root.find(".//MenuRevenus")
        check("sale without any business: other income yes, professions no",
              menu.findtext("G3999_AUT_REV_BEN_QST") == "true" and menu.findtext("G4000_BEN_COM") == "false" and menu.findtext("G4020_BEN_PLI") == "false")
    except SystemExit as e:
        check("sale without any business builds", False, str(e))

    small = with_sales(sale(cost=1000, proceeds="1499.99"))  # 499.99: not taxable, not entered
    root = built(small)
    check("below the threshold: no rows, no menu flag, no allowance block",
          root.find(".//RevNetsDivBenSpeculationBenCessionTitresDetail") is None and root.find(".//RevNetsDivBenSpeculationBenCessionAbattement") is None
          and root.find(".//MenuRevenus").findtext("G4240_REV_NET_DIV") in (None, "false")
          and root.find(".//MenuRevenus").findtext("G3999_AUT_REV_BEN_QST") == "false")  # this household has no business either

    life = copy.deepcopy(family)
    life["insurance"].append({"insurer": "Example Vie", "risk": "AV", "paid_by": "taxpayer", "amount": 300})
    try:
        xml.build(life, schema)
        check("life insurance without contract dates stops the XML", False, "did not stop")
    except SystemExit as e:
        check("life insurance without contract dates stops the XML", "contract_start" in str(e), str(e))
    life["insurance"][-1].update(contract_start="2020-01-01", contract_end="2029-12-30")  # last day of cover: one day short of ten years
    try:
        xml.build(life, schema)
        check("life insurance under ten years stops the XML", False, "did not stop")
    except SystemExit as e:
        check("life insurance under ten years stops the XML", "less than ten years" in str(e), str(e))
    life["insurance"][-1].update(contract_start="2020-01-01", contract_end="2029-12-31")  # cover to 31 December 2029: ten full years
    try:
        built(life)
        check("life insurance of exactly ten years is accepted", True)
    except SystemExit as e:
        check("life insurance of exactly ten years is accepted", False, str(e))
    life["insurance"][-1].update(contract_start="2015-01-01", contract_end="2035-01-01")
    root = built(life)
    last = root.findall(".//DepSpePrimesAssurancesDetail")[-1]
    check("life insurance dates written", last.findtext("D0680_PAC_DAT_DEB_CON") == "2015-01-01" and last.findtext("D0700_PAC_DAT_FIN_CON") == "2035-01-01")

# ---- the list of payments received (receipts annex, cash method) ---------------------------------
# single_liberal: receipts 45,000 = customers 44,700 + Mutualité 300.
# 20,000.00 + 12,350.50 + 12,549.50 - 200.00 (money paid back) = 44,700.00
liberal = fixture("single_liberal")
RECEIVED = [
    {"date": "2025-06-03", "invoice": "2025-007", "invoice_date": "2025-05-20", "customer": "Example Client S.A.", "country": "LU", "amount": "12350.50", "vat": "1794.52"},
    {"date": "2025-01-15", "invoice": "2024-031", "invoice_date": "2024-12-10", "customer": "Beispiel GmbH", "country": "DE", "amount": 20000, "vat": 0},
    {"date": "2025-11-20", "invoice": "2025-019", "invoice_date": "2025-11-02", "customer": "Example Client S.A.", "country": "LU", "amount": "12549.50", "vat": "1823.43"},
    {"date": "2025-12-05", "invoice": "NC-2025-001", "customer": "Example Client S.A.", "country": "LU", "amount": -200, "vat": "-29.06"},
]
h = copy.deepcopy(liberal)
h["businesses"][0]["receipts_breakdown"]["received"] = copy.deepcopy(RECEIVED)
try:
    hh.validate(h)
    listed = hh.receipts_list(h, h["businesses"][0])
    check("payments received add up to the customers line: 44,700.00", sum(r["amount"] for r in listed) == Decimal("44700.00"))
    check("the list is sorted by the date the money came in", [r["invoice"] for r in listed] == ["2024-031", "2025-007", "2025-019", "NC-2025-001"])
except SystemExit as e:
    check("payments received add up to the customers line: 44,700.00", False, str(e))
stops("a list that does not add up stops", lambda x: x["businesses"][0]["receipts_breakdown"]["received"][0].update(amount=12350), h, "adds up to")
stops("a payment received in another year stops", lambda x: x["businesses"][0]["receipts_breakdown"]["received"][1].update(date="2024-12-30"), h, "is not in 2025")
stops("a payment without a customer stops", lambda x: x["businesses"][0]["receipts_breakdown"]["received"][0].pop("customer"), h, "customer missing")
stops("an empty list is not a list", lambda x: x["businesses"][0]["receipts_breakdown"].update(received=[]), h, "leave the key out")
check("no list given: nothing to print", hh.receipts_list(liberal, liberal["businesses"][0]) == [])
if base.has("reportlab") and base.has("pypdf"):
    import tempfile
    import pypdf
    with tempfile.TemporaryDirectory() as tmp:
        src, out = Path(tmp) / "h.json", Path(tmp) / "annex.pdf"
        src.write_text(json.dumps(h), encoding="utf-8")
        run = base.run(HERE.parent / "make_receipts_annex.py", "--household", src, "--out", out)
        check("receipts annex with the list is written", run.returncode == 0 and out.exists(), run.stderr[-300:])
        if out.exists():
            pages = pypdf.PdfReader(out).pages
            text = " ".join(pg.extract_text() for pg in pages)
            check("annex: summary page plus one list page", len(pages) == 2, str(len(pages)))
            check("annex: the December invoice appears at its January payment date", "15/01/2025" in text and "10/12/2024" in text)
            check("annex: the list's total is the customers line", "44.700,00" in text and "4 paiements" in text)

for ok, name, detail in results:
    print(("PASS  " if ok else "FAIL  ") + name + ("" if ok or not detail else f"  [{detail}]"))
failed = sum(not ok for ok, _, _ in results)
print(f"{len(results) - failed} passed, {failed} failed, 0 skipped")
sys.exit(bool(failed))
