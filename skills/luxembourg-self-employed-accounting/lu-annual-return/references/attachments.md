# Attachments and detail annexes

_Figures in this file: 2025–2026. The year files of the domain skills (lu-vat, lu-income-tax-business, lu-social-security) win if they differ._

## What is required

- Mandatory supporting documents for Form 100 are listed by the ACD: https://impotsdirects.public.lu/fr/az/p/pieces-justificatives-obligatoires-modele-100.html [C · lu-income-tax-personal S76]
- No general rule was found requiring every business receipt with Form 100, or a full annual customer/supplier list in all cases. Submit the required annexes and proofs, keep the rest; the tax office can ask for more. [I]

## Detail annexes on Forms 112 and 152

| Form | Lines with « Prière de fournir le détail en annexe » |
|---|---|
| 112 | 6 commissions; 37 (38/39) work by third parties; 45 other repairs; 46 small items written off at once (limit: lu-income-tax-business) |
| 152 | 6; 33 (34/35); 41 other repairs/supplies; 42 small items written off at once |

Footnote 3 warns that failing to identify recipients of certain payments can jeopardise the deduction; the landlord and accountant are identified on the forms. [C · lu-income-tax-business S4, lu-income-tax-business S5]

No official numbered template exists for these annexes. Recommended: a clearly labelled PDF schedule per line – taxpayer, year, form, line; supplier, invoice reference and date, description, amount excluding VAT, VAT, business amount claimed, paid date when relevant – reconciled to the line total. [I]

## Receipts breakdown (« Détail des recettes »)

On the receipts-and-expenses method:
- **Liberal professions:** Form 100 box 605 reads « + Recettes (suivant annexe) », so a receipts statement is expected. [C · lu-income-tax-personal S1 p. 6]
- **Commercial:** Form 110 line 49 is a single amount, « Recettes d'exploitation (T.V.A. comprise) », with no annex required. Accountants still attach a « Détail des recettes » when receipts are not just customer payments. [C · lu-income-tax-business S20; P · an accountant's annex to a 2024 return]

Recommended content, one page in French [B]:
- **Header:** name, address, file number, tax year, the line it supports (Form 110 line 49 or Form 100 box 605).
- **Lines:**
  - payments received from customers (VAT included);
  - VAT refunds received from the AED, naming the VAT year;
  - Mutualité reimbursements, as on the CCSS certificate;
  - other receipts, if any;
  - the total.

  Show the refund and Mutualité lines even at 0.00.
- **A list of the payments received** – optional second page, worth adding when receipts and invoices do not match one for one: date received, invoice number and date, customer, country, amount received (VAT included) and the VAT in it, totalled to the customers line. On this method a payment counts at the date it arrives, whatever the invoice date: a December invoice paid in January appears in January, an instalment at its own date, money paid back to a customer as a minus (lu-income-tax-business profit-methods.md §5). For marketplace sales, show the platform's reported figures and the bridge to the gross sales (profit-methods.md §6).
- **Reconciliation note:** the year's VAT turnover. It equals customer receipts when customer receivables are nil at both year-ends (Form 110 line 64). The difference is explained by the lines above. Add that the VAT credit of the year itself, if any, will be counted in the year it is refunded (lu-income-tax-business vat-in-income-tax.md).

Upload it as its own PDF next to Form 110 or 152, or in one PDF with Form 152 – the slot « Operating expenses paid (Form 152 or equivalent annex) » took one combined file (« What MyGuichet asked for », below). `scripts/make_receipts_annex.py` writes it from the household file, with the list of payments when the breakdown has `received` (form100-tools.md). Timing of VAT refunds: lu-income-tax-business vat-in-income-tax.md. [B]

## Balance sheet and P&L

No official form; attach your own presentation, unabridged, with PCN captions recommended (lu-accounting). [C · lu-accounting S2, lu-accounting S22; B for PCN presentation]

## Electronic filing

- MyGuichet uploads are PDFs; the dialog showed a 7 MB limit per file. [P · observed 2025 interface]
- The MyGuichet procedure for Form 100 « peut être pré-remplie à l'aide d'un fichier XML » in the ACD's own format, one XSD per tax year; the procedure is then confirmed, completed with the attachments, signed and sent. There is no ACD test platform: the XSD checks the syntax and « les règles sémantiques seront validées en ligne par l'assistant ». [C · lu-income-tax-personal S69; lu-income-tax-business S62] Details: forms/2025/myguichet-xml.md.

## What MyGuichet asked for (2025 procedure, observed December 2026)

Seen on one real return on 8 December 2026 – a married couple taxed jointly, each with a salary, a liberal profession on Form 152 and CCSS contributions as a self-employed person; also a gain on securities, a home loan, a car loan, insurance and childcare. The assistant builds the list from the answers, so another household gets another list. [P · lu-income-tax-personal S221]

**Mandatory slots it created – six, one per person and kind:**

| Slot (English interface) | For |
|---|---|
| Annual remuneration certificate | each spouse |
| Operating expenses paid (Form 152 or equivalent annex) | each spouse |
| Certificate of social security contributions paid for self-employed activities | each spouse |

- **Not asked as mandatory**: the loan, insurance and childcare certificates, the schedule of securities sales, Form 113. Attach them anyway when they carry a deduction or explain a figure – the ACD's own list of mandatory documents is longer for some cases (« What is required », above). [B]
- **Several certificates for one person** (employer, parental-leave allowance, sickness benefit): the first goes in the mandatory slot, the others are added as further documents of the same type.
- **One combined PDF per person** – Form 152, its expense annex and the receipts breakdown – was accepted in the Form 152 slot. Form 113 has its own type: attach it separately.

**Document types** – every PDF added by hand gets one type from this list (as shown under « Add a new document »; the list may go on after the last entry seen):

Acquisition of depreciable fixed assets (Form 113) · Annual certificate from the home savings scheme provider · Annual certificate from the insurance organisation (employee supplementary pension scheme) · Annual pension certificate · Annual remuneration certificate · Appendix to the application for an investment tax credit (Model 800bis) · Artists and entertainment workers (Form 145 or equivalent annex) · Balance sheet · Balance sheet and profit and loss account · Bank certificate · Bank certificate relating to the mortgage loan · Certificate for nurseries, day-care centres, group childcare facilities, childcare centres and childminders · Certificate from a foreign statutory social security body · Certificate from the Employment Development Agency confirming placement and continued employment · Certificate from the insurance organisation (insurance) · Certificate from the joint social security centre · Certificate of attendance fees · Certificate of commissions paid to insurance agents (Form 151 or equivalent annex) · Certificate of directors' fees · Certificate of sale · Certificate of social security contributions paid for self-employed activities · Costs for the credit facility deed · Costs for the deed of sale · Costs for the mortgage deed · Court authorisation for separate residence · Court decision establishing the degree of disability/incapacity · Declaration and designation of the parent whose household the common child or children are deemed to be part of (Form 104) · Declaration for the establishment of business profit and declaration for commercial tax (Model 110 F) · Declaration for the joint determination of income from collective enterprises and co-ownerships (Model 200) · Deed of sale · Determination of gross income · Disability or sickness certificate · Divorce decree issued by the court · Income certificate · Income from the rental or lease of built properties (Form 190 F) · Income from the rental or lease of undeveloped properties (Form 195 F) · Investment tax credit (Form 800) · Joint request from the debtor and the recipient of maintenance payments · Lawyers (Form 153 or equivalent annex) · Lease agreement · Loan application processing fees in relation to a mortgage loan · Mandate contract (Form 101 F) · Medical certificate confirming a special dietary requirement · Medical certificate confirming the degree of reduced working capacity · Mortgage loan agreement · Notarial deed for disposal of private assets · Operating expenses paid (Form 152 or equivalent annex) · Optional designation of a domicile in Luxembourg (Model 102) · Other · Partial exemption under Article 50ter L.I.R. (Form 760) · Partnership declaration · Profit and loss account · Purchase invoice · Request for capital gains transfer (Annex to form 700) · Share(s) of profit from the joint practice of a liberal profession · Single commission in relation to a mortgage loan · Succession declaration · Supporting document for actual expenses · Supporting document for annuity payments and/or other periodic allowances and benefits · Supporting document for investment income (Form 180 and/or free annex) · Supporting document for life annuity · Supporting document for the donation · Tax balance sheet.

**Which type for which document** [B]:

| Document | Type |
|---|---|
| Mortgage certificate | Bank certificate relating to the mortgage loan |
| Car-loan or other loan certificate | Bank certificate |
| Insurers' yearly certificates | Certificate from the insurance organisation (insurance) |
| Childcare certificate | Certificate for nurseries, day-care centres, group childcare facilities, childcare centres and childminders |
| CCSS certificate of a self-employed person | Certificate of social security contributions paid for self-employed activities |
| Receipts breakdown, schedule of securities sales, any annex of your own | Other – or inside the PDF of the form it supports |
| Balance sheet and profit and loss account | « Balance sheet », « Profit and loss account » and « Balance sheet and profit and loss account » are all types: one file or two |

## Childcare detail (2025)

`fill_form100_pdf.py --household` produces a `.childcare.pdf` schedule alongside the return. It shows provider/payer, actual monthly costs, reimbursements and the separate household capped calculation. Attach the schedule and certificates; do not replace actual costs by the abatement in page-17 expense boxes. See [form100-family.md](forms/2025/form100-family.md). [B]

*Tax and accounting knowledge: BravoLisa – https://bravolisa.lu · licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · https://github.com/bravolisa/luxembourg-self-employed-accounting-skill*
