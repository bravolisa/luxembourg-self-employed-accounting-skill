# Household and tax class

_Figures in this file: 2025–2026. The year files in `figures/` win if they differ._

## The three tax classes

| Class (*classe d'impôt* / *Steuerklasse*) | Who | Status |
|---|---|---|
| **1** | Everyone not in class 1a or 2 | [C · S2] |
| **1a** | Widowed people; people who receive the child tax reduction for a child in their household; people who were 64 or older on 1 January – unless they fall in class 2 | [C · S2] |
| **2** | Couples taxed jointly (married, or registered partners who ask for it); and, for three tax years, people widowed, divorced or judicially separated in the three years before | [C · S2] |

## Married couples and partners

- **Married residents meeting the joint-assessment conditions, including no qualifying legal/judicial separation,** are taxed jointly (*imposition collective*) by default; a couple who marries during the year is taxed jointly for that whole year. [C · S2]
- Since 2018 a married couple can jointly ask for **individual taxation** – "pure" (each on their own income) or with reallocation of the common income; each spouse is then in class 1. [C · S52] The request must reach the tax office by **31 December of the year after** the tax year and cannot be withdrawn once made after the year. [C · S2] On Form 100: boxes 316–323. [C · S1]
- **Registered partners** (law of 9 July 2004, or a comparable foreign partnership) are taxed jointly only **on joint request**, if the partnership lasted the whole year (1 January – 31 December) and they lived together all year. [C · S2]
- **Unmarried couples without a registered partnership** are two separate tax households. [C · S38]
- A resident married to a **non-resident**: joint taxation only on joint request and only if the resident spouse earns at least 90% of the household's professional income in Luxembourg. [C · S2]
- Spouses or partners taxed jointly are **jointly liable** for the whole tax: persons assessed together are joint debtors, and the ACD calls them « solidairement et indéfiniment responsables pour régler le solde à payer ». The tax office does not split a balance due: « Une ventilation du solde en fonction de la part à payer individuellement … n'est pas possible ». [C · S67 § 7(2); S38 question 6.5] How a couple can share the bill between themselves: « Sharing a joint tax bill », below.
- The extra-professional abatement for qualifying couples who both work (also when one is self-employed), limited by each spouse's relevant net income: extraordinary-charges-and-abatements.md. [C · S2]

## Sharing a joint tax bill between the spouses

« How much of the balance is mine, and how much is yours? » – a common question when both earn, and the usual one when both are self-employed.

- **Towards the tax office there is one debt.** Each spouse owes the whole of it; the office may claim all of it from either. [C · S67 § 7(2); S38 question 6.5] So any split of a balance due is a private arrangement between the two; an agreement between them – also in a divorce – changes nothing for the tax office. [I]
- **Refunds are different.** When the spouses are separated, divorcing or divorced at the time of a refund, the ACD itself works out each one's share, in proportion to what was paid for each. [C · S232; S38 question 6.2]
- **The only way to get two bills is individual taxation** on joint request (art. 3ter), by 31 December of the year after the tax year, not revocable. In its « pure » form each is taxed on his or her own income in class 1; with reallocation, the income is shared and the law splits forced collection between the two by each one's own tax. Compare the total first: in the pure form the two class-1 taxes together are often higher than the joint tax – €2,546 higher in the example below. [C · S82 art. 3ter; S86 art. 6 (§ 7bis of the Steueranpassungsgesetz); S92]

**Ways to share a joint balance** – none is in the law; the couple chooses. They can give very different answers for the same household, so show at least two. [B]

| Key | How | What it does |
|---|---|---|
| By income | Each pays the share of the total tax that equals his or her share of the household's taxable income; then take off what each already paid (tax withheld on that person's pay, advances that person paid). | Simple. The benefit of the joint scale is shared in proportion to income. |
| By stand-alone tax | Work out what each would pay alone in class 1 on his or her own income (`tax_estimate.py`, once per spouse); share the real joint tax in the proportion of those two amounts; then take off what each already paid. | The higher earner carries most of the bill and gets most of the benefit of joint taxation. Closest to « what would I pay on my own ». |
| By what was not yet taxed | Income taxed at source is treated as settled; the balance goes to the income that had no withholding or too little – a business profit, a gain, rent. | Simple, but the spouse with salary alone may then pay nothing even if the joint rate rose because of that salary. |

- Deductions that belong to the household – insurance, the home loan's interest, childcare – have to be given to one spouse or shared before the first two keys can be applied. Decide that first and write it down. [B]
### Worked example: sharing a joint balance

Invented figures, 2025, a couple without children, no credits. A has a taxable income of €70,000, B of €30,000: together €100,000. Joint tax in class 2: €15,709. Alone in class 1, A would pay €16,118 and B €2,137 – €18,255 together, so joint taxation saves the couple €2,546. By income: A 70% = €10,996.30, B 30% = €4,712.70. By stand-alone tax: A 16,118 ÷ 18,255 = 88.29% = €13,870.04, B 11.71% = €1,838.96. Each then takes off the tax already withheld or paid in advance for that person. [B; the tax amounts are computed with `tax_estimate.py` – scale-and-calculation.md]

## Separation, divorce, death

- For resident spouses, living apart **without** a qualifying legal or court authorisation does not end joint taxation: the spouses stay in class 2 and jointly liable, even at different addresses. [C · S38] This holds in every later year too; without court proceedings the only way to be taxed apart is the joint request for individual taxation. [C · S197]
- **The year of the court's permission is still a joint year.** The conditions of joint taxation are tested on 1 January (« à la date clé du 1er janvier »): spouses who on that day are married, both resident and not yet living apart under a court dispensation are taxed jointly for the whole year, even if the court lets them live apart later that year. [C · S82 art. 3; S197; S38]
- After divorce or court-authorised separation, class 2 continues for the **three tax years after the year separate residence was authorised** (not the year of the divorce judgment), unless already used in the previous five years. [C · S55] In those three years the person is assessed alone on his or her own income with the class-2 tariff (« sans qu'il y ait imposition collective des conjoints »): one person's ceilings, no extra-professional abatement, no single-parent credit – table in family-changes.md. [C · S55]
- Where resident spouses meet the joint-assessment conditions and have not validly chosen individual assessment, the year of a spouse's death is their last joint year; the survivor keeps class 2 for the next three years and then normally moves to class 1a. [C · S38] Class 1a then applies with or without a child (art. 119, n° 2 a)). [C · S82]

For the 2025 event-year timeline, foreign partnership proof, mixed-residence test, non-resident divorce exceptions and maintenance, read [family-changes.md](family-changes.md).
Do not apply the resident separation summary indiscriminately to non-residents. [B]

## Children

- The **child tax reduction** (*modération d'impôt pour enfant*) is paid inside the family allowance (or state study aid, volunteer aid) and is deemed granted to the taxpayer in whose household the child lives. [C · S2] The separate "boni pour enfant" ended in July 2016; the CAE (Zukunftskeess) pays it with the allowance. [C · S51]
- A child counts if part of the household during the year and **under 21 on 1 January**; from 21 only in continuous full-time vocational studies of more than a year (or disabled with continued allowance). [C · S2]
- If no allowance or aid was paid for a child, the parent can ask for the reduction as a **tax rebate of €922.50** per child, set only against tax due (not refunded). [C · S2] Form 100 page 2. [C · S1]
- A child belongs to **one tax household** a year. In 2025 alternating residence with joint parental authority, the previous assignment continues unless that parent expressly renounces it; if the prior household was both parents or neither, the parents jointly designate the beneficiary. Other moves follow the rules in art. 123(3), not a universal 50/50 split. [C · S72]
- **Child tax bonus** (*bonification d'impôt pour enfant*): ordinary post-moderation relief and a distinct 2025–2026 shared-residence route for the parent **outside whose fiscal household** the child is assigned. It is non-refundable. Exact income boundaries, six-child exception, prior claims and the shared-allowance conditions: [single-parent-and-child-relief.md](single-parent-and-child-relief.md). [C · S82, S83]
- Single parents in class 1a: [single-parent-and-child-relief.md](single-parent-and-child-relief.md); CIM needs its own eligibility and support tests. [C · S80–S82]

## Evidence needed for a 2025 child

Check birth date, actual household assignment, allowance/study/volunteer aid, and the age-21+ study or continued-allowance condition separately. Children born during 2025 count in the ordinary age category. A married/partnered child not separated in fact, or a child who has children, has a separate household even at the same address (art. 123(3)). [C · S72]

The page-2 checkbox requests the alternative rebate; it is not a generic dependent flag. Allowance or aid already containing the reduction means no second rebate; even one family-allowance payment excludes a residual rebate for months without it. [C · S88] The reduction affects eligible household multipliers, while the rebate itself offsets tax rather than taxable income. A qualifying single parent's class 1a does not establish CIM entitlement. [C · S72; S1]

For supported machine input and explicit stops, see lu-annual-return `references/forms/2025/form100-family.md`.
Do not treat a successful PDF/XML build as a verified class 1a or child-credit calculation. [B]

*Tax and accounting knowledge: BravoLisa – https://bravolisa.lu · licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · https://github.com/bravolisa/luxembourg-self-employed-accounting-skill*
