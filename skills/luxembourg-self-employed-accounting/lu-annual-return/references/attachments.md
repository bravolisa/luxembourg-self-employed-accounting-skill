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

## The working file behind the figures (kept, not uploaded)

The detail annexes cover only the lines the form asks them for. Every other line of Form 152 or 112 – telephone, office costs, postage, bank fees, advertising – shows a total and nothing else; the rent and the accounting fees add the landlord's and the accountant's name, never the documents. Keep one working file, a spreadsheet, that backs every line: [B]

- **One row per document**: form line, date, document number, supplier, description, currency, amount, private part, deductible amount – and on the receipts-and-expenses method the date paid, because that date decides the year (lu-income-tax-business profit-methods.md §5).
- **A summary**: each line of the form with the total of its rows, the amount on the form and the difference between the two, which must be zero.
- **The list of receipts** behind the « Détail des recettes » (next section).

Number the categories by the form of the tax year, not by the labels of a bookkeeping file (lu-income-tax-business forms/2025/form-152.md). A document flagged as a likely duplicate – same supplier, amount and date under two document numbers – is either taken out everywhere (working file, annex and form) or kept everywhere and put on the list of points for the person to check; never out of the list and still in the form's total. Give the file to the person together with the return. It is not uploaded: it is what answers the tax office when it asks for the detail of a line. [B]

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

Upload it as its own PDF next to Form 110 or 152, or in one PDF with Form 152 – the slot « Operating expenses paid (Form 152 or equivalent annex) » took one combined file (forms/2025/myguichet-attachments.md). `scripts/make_receipts_annex.py` writes it from the household file, with the list of payments when the breakdown has `received` (form100-tools.md). Timing of VAT refunds: lu-income-tax-business vat-in-income-tax.md. [B]

## Balance sheet and P&L

No official form; attach your own presentation, unabridged, with PCN captions recommended (lu-accounting). [C · lu-accounting S2, lu-accounting S22; B for PCN presentation]

## Electronic filing

- MyGuichet uploads are PDFs; the dialog showed a 7 MB limit per file. [P · observed 2025 interface]
- **The attachments are complete before the return goes to the second signatory, or is sent.** Guichet's tutorial for a joint return with two signatures: first signature, then the attachments – « C'est seulement après avoir terminé cette étape que vous pouvez envoyer la déclaration d'impôt dans l'espace personnel de votre conjoint ou partenaire ». [C · lu-income-tax-personal S233] With a private mandate, the signed mandate and the other mandatory documents come before « Transmettre ». [C · lu-income-tax-personal S206] The mandatory slots, the attachment type of every other document, how to prepare the files, the two signatures and the spouse's eSpace identifier: [forms/2025/myguichet-attachments.md](forms/2025/myguichet-attachments.md).
- Beyond the mandatory slots, attach at the same moment the proof behind each figure: Form 113, the loan certificates, the insurance certificates in one PDF, the CAE and CNS certificates, the childcare certificates, and any schedule the return sums up in one line. [B]
- The MyGuichet procedure for Form 100 « peut être pré-remplie à l'aide d'un fichier XML » in the ACD's own format, one XSD per tax year; the procedure is then confirmed, completed with the attachments, signed and sent. There is no ACD test platform: the XSD checks the syntax and « les règles sémantiques seront validées en ligne par l'assistant ». [C · lu-income-tax-personal S69; lu-income-tax-business S62] Details: forms/2025/myguichet-xml.md.

## Childcare detail (2025)

`fill_form100_pdf.py --household` produces a `.childcare.pdf` schedule alongside the return. It shows provider/payer, actual monthly costs, reimbursements and the separate household capped calculation. Attach the schedule and certificates; do not replace actual costs by the abatement in page-17 expense boxes. See [form100-family.md](forms/2025/form100-family.md). [B]

*Tax and accounting knowledge: BravoLisa – https://bravolisa.lu · licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · https://github.com/bravolisa/luxembourg-self-employed-accounting-skill*
