# Open points – lu-annual-return

## RET-O-01 · 2025 household XML import and calculation read-back
- Question: Does the 2025 MyGuichet assistant import the generated children, childcare-period and own-home records with the intended attribution, dates and allowed amounts?
- Why it matters: XSD validity checks structure, not the assistant's semantic calculation or imported summary.
- Working answer: The generated XML passes the official 2025 schema and independent value checks. [B · lu-income-tax-personal S75] The ACD tutorial's 2024 screenshots corroborate several field codes, but do not verify 2025 runtime behaviour. [I · lu-income-tax-personal S61] Actual 2025 import and read-back remain unverified. The 2025 PDF has a distinct transitional child-bonus request C.1837; the XSD bonus field G2780_ENF_DEM_BONI describes only prior household membership. Do not assume this field imports the new route correctly. CIM support and already-paid-CIM reconciliation also remain untested in the assistant. [O · lu-income-tax-personal S1; lu-income-tax-personal S75] The 2025 cross-border research adds manual PDF requests, percentage allocations and exempt-income home/contribution columns only. Non-resident eligibility/rate calculations, family transitions and live XML attribution remain unverified; forms/2025/cross-border-household.md retains the stops. [B]
- Who can settle: ACD / MyGuichet support and an authorised integration check using an appropriate test route.
- Status: open

- 2026-11-04 remaining-three review: manual PDF/XSD coverage now includes pensions, capital, donation carryforwards, rental and extraordinary charges. Raw costs, gross income, allowed relief and credits already paid are distinct. Variable care rows, pooled article-127bis totals and these additional branches have not been imported/read back live. No automation claim added. [C · lu-income-tax-personal S1; lu-income-tax-personal S75; B for coverage status]

- 2026-11-04 salary review: domestic SRF5/SALF election rendering, the contribution fields' before/after-nondeductible arithmetic, per-block FD shares and employee credits require authoritative semantics/live read-back. Flat regimes now stop in automatic tools; schema comments alone do not settle contribution subtraction. [O · lu-income-tax-personal S75]

- Automation review 2026-11-04: Added offline-valid consumer-interest, donation, regular monthly CIM support/paid-credit and zero-history own-life PU fields. The residence registry/keyref is verified. Donation gross-versus-allowed PDF convention is explicit; PU prior-use retained recap remains live-unverified and XML stops. No live acceptance claimed. Paper C0228 requests only an unpaid remainder by documented inference; XML ENF_CRE_IMP retains the separate annual-application meaning. The distinction still needs live read-back. No-income A0237 completion remains outside mapper scope. [I/B/O]

- Handoff repair 2026-11-04: offline support now includes reviewed actual salary costs, occupational/voluntary contributions, PACS common-child election, self-paid adult medical costs, certified payroll exemptions and dated workplaces. Exact-date pension guards added. No live import or read-back occurred; paid/allowed/net distinctions and benefit workplace semantics remain explicit. [B]

Employer-interest and termination exemption mappings remain reviewed manual bridges; this 2026-11-05 research did not verify live 2025 XML or calculate a domestic election. [B/O]
- 2026-12-09: narrowed. A first real 2025 import and read-back took place on 8 December 2026 – a married couple taxed jointly, with children, a full-year childcare row, own-home interest with its ceiling, salaries, two liberal professions, CCSS contributions with the Mutualité lines and a car loan's interest. It was imported as written, except that the portal refused the children's code DP, which the published schema lists, and asked for fields the schema makes optional (forms/2025/myguichet-xml.md « A second real return »). Still unseen live: several childcare providers with changing months, partners, the single-parent credit, the child bonus, the status-change fields, and the builder's own output for sales of securities (RET-O-07). [P · lu-income-tax-personal S221]

## RET-O-02 · CISSM article 139quater(6) request channel
- Question: The tax credit for minimum-wage earners (CISSM) can be claimed after the end of the year for salary taxable in Luxembourg on which no tax-card withholding was made (art. 139quater(6) LIR). With which form or through which channel?
- Why it matters: The right exists, but entering it in a Form 100 box that does not exist could lose the claim.
- Working answer: Keep the evidence – monthly pay, hours, social-insurance affiliation and proof that no tax card was used – and get the procedure from the ACD (its RTS offices handle tax on wages). Do not treat it as an ordinary yearly deduction. [C · lu-income-tax-personal S82; O for the channel]
- Who can settle: ACD procedural guidance or written clarification.
- Status: open

## RET-O-03 · Mandatory XML workplace for direct replacement benefits
- Question: The MyGuichet file needs a workplace commune for every salary. For sickness, maternity, accident or unemployment pay that comes on its own certificate, with no real workplace, which commune – if any – goes there?
- Why it matters: The office that pays the benefit is not a workplace; an invented commune could distort the return.
- Working answer: Classify the benefit correctly as employee income and use paper boxes 709/710. The tools handle the calculation and the PDF for the reviewed cases. The XML file stops unless an authoritative source shows what to enter: that the schema makes the field compulsory does not say what goes in it. The commune list has had a code « AUTR » since the 2024 schema, but nothing says it means « no workplace ». [C · lu-income-tax-personal S1; lu-income-tax-personal S75; O for runtime semantics]
- Who can settle: ACD/MyGuichet support or official import documentation.
- Status: open
- 2026-12-09: on a real 2025 upload, records for a parental-leave allowance and a directly paid sickness benefit with pay kind « A » and a description were imported and shown as « Other (specify) ». The commune question is unchanged: « AUTR » is the list's only value that is not a commune and has no documentation. New: for a self-employed person these benefits are income of the business by the law (art. 11 n° 1a LIR), not a salary record at all – lu-income-tax-business IT-O-36. [P · lu-income-tax-personal S221; C · lu-income-tax-personal S75; lu-income-tax-personal S82]

## RET-O-04 · Actual occupational contributions above the statutory cap in XML
- Question: Does the 2025 assistant cap RCS_COT_CONT_NEX/CONJ_NEX automatically when actual employee contributions exceed the per-person deduction cap?
- Why it matters: Writing the retained cap into an actual-paid field falsifies the certificate; writing actual paid without proven cap semantics may overstate relief.
- Working answer: The fields D1680_RCS_COT_CONT_NEX and D1700_RCS_COT_CONJ_NEX take the personal contributions **paid** (« Cotisations versées »), not the capped amount; the amount kept after the tax cap is a separate field of the 2025 schema, in the recap of special expenses – D3426_RDS_RCS_RET_CONT_NEX / D3846_RDS_RCS_RET_CONJ_NEX, « Montant retenu pour le calcul de l'impôt ». [C · lu-income-tax-personal S75] The recap need not be pre-filled: the assistant calculates it – documented for tax year 2021 and visible on the ACD's screenshots of the 2024 assistant (declared amount, ceiling and retained amount side by side). [C · lu-income-tax-personal S171, lu-income-tax-personal S61 for 2021 and 2024; I for 2025 – high confidence] So the amount actually paid is what the field asks for, also above the cap; that the 2025 assistant then retains the capped amount, and how it treats the salary-block field S0460 next to D1680, was not seen on a 2025 return. [O] Until one import and read-back shows it, preserve actual payments in the case and annex, keep the statutory deduction in calculation and paper 1605/1606, and keep the above-cap XML stop. [B]
- Who can settle: ACD/MyGuichet support and an authorised test import.
- Status: open

## RET-O-05 · MyGuichet status codes in a year of change
- Question: In the electronic return, is a person who was separated by court permission before the year entered as « Séparé(e) » or as « Marié(e) » on 1 January, and is a spouse who died in the year given the status « Décédé(e) » with the date of death?
- Why it matters: In 2021 the assistant decided from these codes whether the return has spouse pages; a wrong code could open or close them.
- Working answer: Enter the status held on 1 January with the date it began, then one entry per status that began in the year, in date order. [I – high · lu-income-tax-personal S75; lu-income-tax-personal S171] Separated by court permission before the year: `SV` on 1 January, then `DI` at the divorce. A death: the survivor `MA` then `VE`, the deceased `MA` then `DE`. [I – medium] The household file states the codes and the builder writes them as given (forms/2025/family-events.md); check the identity pages in the assistant. [B]
- Who can settle: ACD; one import with read-back.
- Status: open

## RET-O-06 · « Current » address: the day of filing or 31 December
- Question: Is the current address of the return (paper boxes 116–125, XML `G0500`) the address on the day of filing or the one on 31 December of the tax year?
- Why it matters: A move after the tax year and before filing; the earlier-address block and the XML list are only for moves inside the tax year.
- Working answer: The address on the day of filing; a move after 31 December is not an "other address" of the year. [I – medium · lu-income-tax-personal S1; lu-income-tax-personal S75]
- Who can settle: ACD.
- Status: open

## RET-O-07 · Sales of securities in MyGuichet: country, many lots, costs
- Question: In the securities rows of the 2025 assistant: (a) what does « pays de réalisation » mean for a listed share – the country that taxes, the company's, the stock exchange's or the broker's; (b) how does the assistant read a row that groups several lots, with dates up to six months apart, and a row whose dates are further apart; (c) where do the purchase and sale costs go, the block having no field for them; (d) does it apply the €500 threshold itself; (e) on the paper form, does a holding of 10% or less sold within six months go on line A.1 or B.1 of page 11?
- Why it matters: On a real upload a row with the broker's country went into the exempt column and out of the taxable income. A wrong grouping could make a taxable gain look non-speculative.
- Working answer: (a) the country that taxes the gain – `LU` for a resident whose gain Luxembourg taxes; (b) group lots so that each row's earliest purchase and latest sale are within six months, never one row for the year; (c) purchase costs in the purchase price, selling costs off the sale price, said in the annex; (d) not known – enter rows only when the year's result is taxable, and compare MyGuichet's taxable income with your own. (e) B.1, boxes 1109 / 1110, said in the annex. [P · lu-income-tax-personal S221 for (a) and (b) as seen on one upload; I for the rest; lu-income-tax-personal S75 for the fields]
- Who can settle: ACD / MyGuichet help.
- Status: open

## RET-O-08 · MyGuichet attachments: after sending, the remuneration slots, before or after the first signature
- Question: In the 2025 Form 100 procedure: (a) can a document still be added after the return was sent, and how; (b) does the assistant create one « Annual remuneration certificate » slot per person, or one per salary block or certificate; (c) can the attachments always be added before the first signature, as seen once, or only after it, as Guichet's tutorial shows; (d) must the spouse entered first in the return be the one who fills it in and signs first?
- Why it matters: A proof that is missing after sending; a benefit certificate that gets no slot of its own is easily forgotten.
- Working answer: (a) not tried – attach everything before the return goes to the second signatory or is sent; (b) one slot per spouse with a salary was seen on a return with four salary blocks – add the other certificates by hand, as « Annual remuneration certificate »; (c) the tutorial's order is the sure one – first signature, attachments, then the return goes to the spouse; uploading before any signature worked once, and how the signing then went was not recorded; (d) the tutorial calls the person who fills in « contribuable » and wants the second certificate to belong to the person entered as spouse or partner – so let the spouse entered first fill in and sign first. [P · lu-income-tax-personal S235; C · lu-income-tax-personal S233 for the tutorial's order; I for (d)]
- Who can settle: Guichet.lu Helpdesk; ACD.
- Status: open

*Tax and accounting knowledge: BravoLisa – https://bravolisa.lu · licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · https://github.com/bravolisa/luxembourg-self-employed-accounting-skill*
