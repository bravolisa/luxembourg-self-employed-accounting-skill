# Sales of securities within six months – household input and MyGuichet rows (2025)

The rules – what is speculative, lots, costs, currency, losses, the €500 threshold, the paper boxes – are in lu-income-tax-personal speculation-gains.md. This page says what the household file carries, what the tools write and where they stop. [B]

## What the tools do

- They carry **rows you have already worked out in euros** from the broker's report. They do not read a broker's report, match lots or convert currencies.
- They add the taxable gain to the indicative taxable income, fill page 11 of the PDF (box 1109 for the taxpayer, 1110 for the spouse) and write the MyGuichet rows with the questions the assistant asks.
- **A gain below the threshold is not written.** When the year's net gain is below the threshold, the tools write no row, no box and no menu answer: a gain that is not taxable is not entered in the return. [C · lu-income-tax-personal S224] The build says so in a note.
- **A net loss stops the tools.** Losses are reported, and they can only be set off against a gain of the same year on property held longer or on a substantial shareholding – which the tools do not carry. With such a gain, enter the sales and the gain in MyGuichet; without one the loss has no effect: leave the key out and keep the schedule. [C · lu-income-tax-personal S224; lu-income-tax-personal S82 art. 102(14)]
- **The threshold and the set-off are for the year's total**, not for securities alone. The tools therefore ask you to confirm `no_other_speculation_results: true` – no crypto-asset or other movable asset, no property sold within the period, no short sale in the year. With any of these, enter everything in MyGuichet. [C · lu-income-tax-personal S82 art. 99bis(2)]
- They stop – rather than choose – where the law is not settled or the case is outside their reach: next section.

## `securities_sales`

```json
"securities_sales": {
  "evidence": "Broker's yearly report 2025 and the lot schedule (case folder)",
  "no_other_speculation_results": true,
  "prior_allowance_130_4": {"taxpayer": false, "taxpayer_former_spouse": false,
                            "spouse": false, "spouse_former_spouse": false},
  "rows": [
    {"owner": "taxpayer", "name": "Actions et options cotées, janvier à mai 2025 (détail en annexe)",
     "held_percent": 0, "country": "LU", "cash_sale": true,
     "acquired": "2025-01-08", "sold": "2025-05-30", "cost": 41250.00, "proceeds": 44980.00}
  ]
}
```

| Key | Meaning |
|---|---|
| `evidence` | Where the broker's report and your lot schedule are. Required |
| `no_other_speculation_results` | `true` after asking: the year has no other gain or loss under art. 99bis. Required |
| `rows[].owner` | `taxpayer` or `spouse` – whose account it is. A joint account: split the rows by each one's share and say so in the annex |
| `name` | « Nom de l'organisme »: the company, or for a group of sales a short description. At most 100 characters |
| `held_percent` | The highest share of the company held. The file needs it even for a small holding: `0` for a small position in a listed company. Above 10 it is a substantial shareholding and the tools stop [C · lu-income-tax-personal S75 for the field; B for 0] |
| `country` | « Pays de réalisation ». Must be `LU`: the country that taxes the gain, not the broker's or the company's country. The schema does not explain the field; on a real upload a row with `US` went into the exempt column and out of the taxable income. [C · lu-income-tax-personal S75; P · lu-income-tax-personal S221; I] A gain another country may tax under a convention is not covered. What the field means is not settled (RET-O-07): say in the annex what you entered and why |
| `cash_sale` | `true` – sold, or expired, for cash. The file then answers No to « S'agit-il d'un échange de titres au sens de l'article 22bis L.I.R. ? » and to « Renoncez-vous à l'application des dispositions de l'article 22bis L.I.R. ? ». A merger or share-for-share exchange is not covered [C · lu-income-tax-personal S75 for the questions] |
| `acquired`, `sold` | One purchase date and one sale date per row, ISO. The sale is in the tax year; at most six months apart |
| `cost`, `proceeds` | Euros, two decimals. The block has no field for costs: put the purchase fees into `cost` and take the selling fees off `proceeds`, and say so in the annex [C · lu-income-tax-personal S75 for the fields; I for the costs] |
| `prior_allowance_130_4` | Four explicit answers. MyGuichet asks « Avez-vous déjà bénéficié personnellement des dispositions de l'article 130(4) L.I.R. au cours des 10 années antérieures ? » and whether a former spouse used your allowance, for each person, as soon as a sale is declared – although that allowance never applies to a speculation gain. Ask the household; any Yes stops the tools (the years and amounts are entered by hand) [C · lu-income-tax-personal S75; P · lu-income-tax-personal S221] |

**The tools stop when**: other speculation results are not ruled out; a net loss; a key they do not read (`fees`, `currency` – amounts are euros, worked out before); a country other than `LU`; no `cash_sale` confirmation; more than 10% held; a sale before the purchase (short sale); a sale outside the tax year; more than six months between a row's two dates; more than ten rows for one person; an allowance already used; a household that was not resident for the full year; a year other than 2025; and when the spouses' results give a different taxable amount depending on whether their gains and losses are pooled (lu-income-tax-personal PIT-O-49).

## Many lots, ten rows

- The file takes **at most ten rows per person**, and a row has **one** purchase date and **one** sale date. There is no field for the gain and none that says « speculative »: the assistant works from the dates and prices. [C · lu-income-tax-personal S75; I]
- **Group the lots so that each row's earliest purchase and latest sale are within six months.** `acquired` is the group's earliest purchase, `sold` its latest sale, `cost` and `proceeds` the sums – each lot converted to euros first. On a real return about a hundred lots fitted into a handful of rows this way. [P · lu-income-tax-personal S221]
- One row for the whole year would carry dates more than six months apart. Nothing says how MyGuichet reads that; it may treat the sale as not speculative and so not taxable. The tools refuse such a row. [I]
- Attach the lot schedule and the broker's report as documents of type « Other » (myguichet-attachments.md).

## What is written

- **PDF**: `N.1109` (taxpayer) and `N.1110` (spouse), page 11 line B.1; the form's own totals carry them to page 20.
- **XML**:
  - menu – « other income » Yes, « Revenus nets divers » Yes, and for each person the answer on « Cession à titre onéreux de titres ou participations »;
  - one `RevNetsDivBenSpeculationBenCessionTitresDetail` per row under the person's `RevenusNetsDivers`;
  - the art. 130(4) questions for both persons in the taxpayer's block – for a couple `N4005`, `N4036`, `N4065`, `N4095`, all No; for a single filer `N4005` and `N4035`.
- `--minimal` leaves the section out.

## Checked on the real system?

Partly. A real 2025 return was uploaded on 8 December 2026 with rows of this shape typed into the file by hand; the assistant took them, asked the art. 22bis and art. 130(4) questions the builder now answers, and showed the country trap. The builder's own output of this section – and the single filer's `N4035` – has not been uploaded yet: RET-O-07, RET-O-01. Compare MyGuichet's taxable income with yours before signing (`read_myguichet_summary.py --expect`). [P · lu-income-tax-personal S221; B]

## Not covered

Other movable assets – crypto-assets, gold – have their own block (`RevNetsDivBenSpeculationBenCessionMobDetail`): enter them in MyGuichet. Also by hand: property, substantial shareholdings, exchanges of securities, short sales, an art. 130(4) allowance already used, and anything where options or other derivatives need more than a row of their own (lu-income-tax-personal PIT-O-51).

*Tax and accounting knowledge: BravoLisa – https://bravolisa.lu · licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · https://github.com/bravolisa/luxembourg-self-employed-accounting-skill*
