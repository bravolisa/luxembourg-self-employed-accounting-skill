# Copyright 2026 BravoLisa (https://bravolisa.lu) – https://github.com/bravolisa/luxembourg-self-employed-accounting-skill
# SPDX-License-Identifier: Apache-2.0
"""2025 sales of privately held securities within six months (speculation gains, art. 99bis L.I.R.).

Rules: lu-income-tax-personal references/speculation-gains.md. Input contract, what is written and
where this module stops: lu-annual-return references/forms/2025/form100-securities.md.

The module carries rows the preparer has already worked out in euros from the broker's report. It
does not read a broker's report, match lots or convert currencies. It stops wherever the law's
answer is not settled, rather than pick one reading.
"""
import calendar
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

SIDES = ('taxpayer', 'spouse')
MAX_ROWS = 10  # the schema's maxOccurs for one person's securities rows
ALLOWANCE_KEYS = ('taxpayer', 'taxpayer_former_spouse', 'spouse', 'spouse_former_spouse')
TOP_KEYS = {'evidence', 'prior_allowance_130_4', 'no_other_speculation_results', 'rows'}
ROW_KEYS = {'owner', 'name', 'held_percent', 'country', 'cash_sale', 'acquired', 'sold', 'cost', 'proceeds'}


def need(ok, message):
    if not ok:
        sys.exit(message)


def money(value, label):
    try:
        v = Decimal(str(value))
        valid = v.is_finite() and v >= 0 and v == v.quantize(Decimal('.01'))
    except (InvalidOperation, ValueError):
        valid = False
    need(valid, f'{label}: give a non-negative amount in euros with at most two decimals')
    return v


def iso(value, label):
    try:
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        sys.exit(f'{label}: give an ISO date YYYY-MM-DD')


def six_months_after(d):
    """The same day six calendar months later; the month's last day when that day does not exist."""
    month = d.month + 6
    year, month = d.year + (month - 1) // 12, (month - 1) % 12 + 1
    return date(year, month, min(d.day, calendar.monthrange(year, month)[1]))


def years_after(d, years):
    """The same day some years later (29 February -> 28 February)."""
    return date(d.year + years, d.month, min(d.day, calendar.monthrange(d.year + years, d.month)[1]))


def rows(h, side=None):
    data = h.get('securities_sales') or {}
    return [r for r in data.get('rows', []) if side is None or r.get('owner') == side]


def validate(h, f=None):
    data = h.get('securities_sales')
    if data is None:
        return
    need(isinstance(data, dict) and isinstance(data.get('rows'), list) and data['rows'],
         'securities_sales: give "rows" (at least one), "prior_allowance_130_4" and "evidence"; leave the key out when nothing was sold')
    need(int(h['tax_year']) == 2025, 'securities_sales: supported for tax year 2025 only')
    need(h.get('resident_full_year') is True,
         'securities_sales: set resident_full_year=true; for a non-resident or a part-year resident the taxing country needs review')
    for key in data:
        need(key in TOP_KEYS or key.startswith('_'), f"securities_sales: '{key}' is not a key this tool reads ({', '.join(sorted(TOP_KEYS))})")
    need(data.get('no_other_speculation_results') is True,
         'securities_sales: confirm no_other_speculation_results=true – the year has no other gain or loss under art. 99bis '
         '(crypto-assets or other movable assets, a property sold within the period, a short sale). The threshold and the set-off '
         'of losses are for the year\'s total: with other such results, enter all of them in MyGuichet')
    need(isinstance(data.get('evidence'), str) and data['evidence'].strip(),
         'securities_sales: evidence required – the broker\'s yearly report and the lot schedule behind the rows')
    year = int(h['tax_year'])
    for i, r in enumerate(data['rows'], 1):
        label = f'securities_sales row {i}'
        need(isinstance(r, dict), f'{label}: each row is an object')
        for key in r:
            need(key in ROW_KEYS or key.startswith('_'),
                 f"{label}: '{key}' is not read. Amounts are euros in cost and proceeds – fees and currency conversion are worked in before")
        need(r.get('owner') in SIDES and h.get(r['owner']), f'{label}: owner must be a person in this return')
        need(isinstance(r.get('name'), str) and 0 < len(r['name'].strip()) <= 100, f'{label}: name of the company or a short description, at most 100 characters')
        try:
            pct = Decimal(str(r.get('held_percent')))
            ok = pct.is_finite() and 0 <= pct <= 100
        except (InvalidOperation, ValueError):
            ok = False
        need(ok, f'{label}: held_percent is the highest share of the company held, 0 to 100 – missing is not zero')
        need(pct <= 10, f'{label}: more than 10% held is a substantial shareholding (art. 100 L.I.R.); not covered – enter it in MyGuichet')
        need(r.get('country') == 'LU',
             f'{label}: country must be "LU" – the country that taxes the gain, not the broker\'s or the company\'s country. '
             'MyGuichet puts a row with another country in the exempt column. A gain another country may tax under a convention needs review')
        need(r.get('cash_sale') is True,
             f'{label}: confirm cash_sale=true (sold or expired for cash). An exchange of securities (art. 22bis L.I.R.) is not covered')
        acquired, sold = iso(r.get('acquired'), f'{label} acquired'), iso(r.get('sold'), f'{label} sold')
        need(sold.year == year, f'{label}: the sale is not in tax year {year}')
        need(acquired <= sold, f'{label}: a sale before the purchase (short sale) needs review; not covered')
        need(sold <= six_months_after(acquired),  # « ne dépasse pas six mois »: the same day six months later is still inside
             f'{label}: more than six months between the earliest purchase and the latest sale. This tool carries speculation '
             'gains only, and MyGuichet reads the two dates of a row: group the lots so that each row stays within six months, '
             'and leave out sales of securities held longer (not taxable below a substantial shareholding)')
        money(r.get('cost'), f'{label} cost')
        money(r.get('proceeds'), f'{label} proceeds')
    for side in SIDES:
        need(len(rows(h, side)) <= MAX_ROWS, f'securities_sales: more than {MAX_ROWS} rows for the {side}; group the lots (each group within six months)')
    prior = data.get('prior_allowance_130_4')
    wanted = ALLOWANCE_KEYS if h.get('spouse') else ALLOWANCE_KEYS[:2]
    need(isinstance(prior, dict) and all(type(prior.get(k)) is bool for k in wanted),
         'securities_sales: prior_allowance_130_4 needs an explicit true or false for ' + ', '.join(wanted)
         + ' – MyGuichet asks these questions as soon as a sale is declared; ask the household, do not assume')
    need(not any(prior.get(k) for k in wanted),
         'securities_sales: an art. 130(4) allowance used in the last ten years needs its years and amounts; enter them in MyGuichet')
    if f is not None:
        result(h, f)


def result(h, f):
    """Net gain per person and what is taxable.

    The year's threshold is strict: a total below it is not taxable, a total at or above it is taxable
    in full. Whether spouses taxed jointly pool their gains and losses for the threshold is not
    settled (PIT-O-49): both readings are computed and the tool stops when they differ.
    """
    threshold = Decimal(str(f['speculation_gain_threshold']))
    net = {side: sum((money(r['proceeds'], 'proceeds') - money(r['cost'], 'cost') for r in rows(h, side)), Decimal(0)) for side in SIDES}

    def taxed(amount):
        return amount if amount >= threshold else Decimal(0)

    pooled = taxed(net['taxpayer'] + net['spouse'])
    separate = {side: taxed(net[side]) for side in SIDES}
    need(pooled == sum(separate.values(), Decimal(0)),
         'securities_sales: the two spouses\' results give a different taxable amount depending on whether their gains and '
         f"losses are pooled (taxpayer {net['taxpayer']}, spouse {net['spouse']}; pooled {pooled}, separately "
         f"{sum(separate.values(), Decimal(0))}). The law does not settle it (PIT-O-49): decide with the tax office and enter the rows in MyGuichet")
    need(pooled > 0 or all(v >= 0 for v in net.values()),
         'securities_sales: a net loss. It can only be set off against gains of the same year on property held longer or on a '
         'substantial shareholding (art. 102(14) L.I.R.), which these tools do not carry: with such a gain, enter the sales and the '
         'gain in MyGuichet; without one the loss has no effect – leave the key out and keep the schedule')
    return {'net': net, 'taxable': separate, 'total': pooled, 'threshold': threshold}


def taxable(h, f):
    return result(h, f)['total'] if rows(h) else Decimal(0)


def declared(h, f):
    """Rows go into the return only when something is taxable: a year's gain below the threshold is not
    entered (Guichet.lu: such gains « ne sont pas reportées dans la déclaration »). A net loss stops in result()."""
    return bool(rows(h)) and taxable(h, f) > 0


def pdf_values(h, f):
    """Page 11, section B line 1 « Bénéfice de spéculation », non-exempt columns."""
    if not declared(h, f):
        return {}
    res = result(h, f)
    return {box: res['taxable'][side] for side, box in (('taxpayer', 'N.1109'), ('spouse', 'N.1110')) if res['taxable'][side]}


def add_menu(m, h, f):
    """Income menu: miscellaneous income, sale of securities, per person."""
    m.add('REV_NET_DIV', declared(h, f))
    if declared(h, f):
        m.add('RND_TIT_PAR_CONT', bool(rows(h, 'taxpayer')))
        if h.get('spouse'):
            m.add('RND_TIT_PAR_CONJ', bool(rows(h, 'spouse')))


def add_xml(data, h, f):
    """data: {'taxpayer': node, 'spouse': node} – the persons' income blocks."""
    if not declared(h, f):
        return
    for side in SIDES:
        mine = rows(h, side)
        if not mine:
            continue
        block = data[side].one('RevenusNetsDivers').one('RevNetsDivBenSpeculationBenCession')
        for r in mine:
            row = block.add('RevNetsDivBenSpeculationBenCessionTitresDetail')
            row.add('RND_A_PAR_NOM_ORG', r['name'].strip())
            row.add('RND_A_PAR_PCT_DET', Decimal(str(r['held_percent'])))
            row.add('RND_AB_PAYS_REA', r['country'])
            row.add('RND_AB_INF_DAT_ACQ', r['acquired'])
            row.add('RND_AB_INF_PRX_ACQ', money(r['cost'], 'cost'))
            row.add('RND_AB_INF_DAT_CES', r['sold'])
            row.add('RND_AB_INF_PRX_CES', money(r['proceeds'], 'proceeds'))
            row.add('RND_A_ECH_22B_QST', False)  # a sale for cash is not an exchange of securities
            row.add('RND_A_REN_22B_QST', False)
    # The art. 130(4) questions for both persons sit in the taxpayer's block.
    ab = data['taxpayer'].one('RevenusNetsDivers').add('RevNetsDivBenSpeculationBenCessionAbattement')
    own = ab.add('RevNetsDivAbattementCont')
    own.add('N4005_RND_CESS_ABT_QST', False)
    own.add('N4036_RND_CESS_ABT_QST' if h.get('spouse') else 'N4035_RND_CESS_ABT_QST', False)
    if h.get('spouse'):
        other = ab.add('RevNetsDivAbattementConj')
        other.add('N4065_RND_CESS_ABT_QST', False)
        other.add('N4095_RND_CESS_ABT_QST', False)
