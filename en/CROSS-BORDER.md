---
layout: default
title: "Ties to Two Countries"
last_reviewed: 2026-12-25
parent: "For Different Audiences"
nav_order: 2
description: "You live in the US but still have accounts abroad, or you came on a student visa"
permalink: /CROSS-BORDER/
---

# Ties to Two Countries

{% include reviewed.html %}

> ⚠️ **This is educational material, not financial or tax advice.** The rules on this page are complex and the penalties are large: before you act, talk to a CPA or Enrolled Agent who handles international cases.

---

## Who This Page Is For

- You live in the US and still have accounts, deposits, a broker or funds abroad.
- You came to the US on an F, J, M or Q visa and buy stocks or ETFs here.
- You are a US citizen or Green Card holder living in another country. Part 1 is for you: moving abroad doesn't end your US tax duties.

Live outside the US and have neither US citizenship nor a Green Card? You need the [Non-US Residents](/investing-course/en/NON-RESIDENTS/) section.

## How the IRS Sees You

Citizenship and visa type don't settle this on their own. What matters is whether you are a US tax resident.

| Who you are | IRS status | What it means |
|-------------|------------|---------------|
| US citizen or Green Card holder | Resident, even while living abroad | Tax on worldwide income, reports on foreign accounts |
| Work visa (H-1B, L-1, O-1) | Usually a resident, based on days in the US | Same as above |
| Student on F, J, M, Q | Usually a nonresident for the first 5 calendar years | A different return and 30% on gains — see Part 2 |
| Teacher or researcher on J, Q | Usually a nonresident for the first 2 calendar years | Same as a student |

> ℹ️ Days are counted with the Substantial Presence Test: at least 31 days this year and 183 days over three years, where last year counts at 1/3 and the year before at 1/6. A partial year on a student visa counts as a full one: arrive in December and one of your five years is already used.

---

## Part 1. You Are a US Resident With Accounts Abroad

### What You Need to File

These are reports, not taxes. You file them even if the account earned nothing.

| Form | When you need it | Where and by when |
|------|------------------|-------------------|
| **Schedule B, Part III** | You had at least one account abroad, of any size | With Form 1040 |
| **FBAR** (FinCEN Form 114) | The highest balances of all your foreign accounts during the year add up to more than $10,000 | Separately, online with FinCEN, not the IRS. Due April 15, with an automatic extension to October 15 |
| **Form 8938** | You live in the US and hold foreign assets above $50,000 on December 31 or above $75,000 on any day. For a married couple filing jointly: $100,000 and $150,000. If you live abroad: $200,000 and $300,000, or $400,000 and $600,000 for a couple | With Form 1040 |
| **Form 8621** | You own part of a foreign fund | One form per fund, with Form 1040 |

FBAR and Form 8938 don't replace each other. If you meet both tests, file both.

> 💡 **Example.** You have $4,000 in a bank abroad, $5,500 with a broker and $1,500 in a deposit. Each account is small, but together they make $11,000, which is more than $10,000. All three go on the FBAR.
>
> The peaks count even if they fall on different days. Move the same $6,000 from one foreign account to another in June, and for the FBAR that is $6,000 + $6,000 = $12,000.

### What Counts and What Doesn't

| Counts | Doesn't count |
|--------|---------------|
| Bank accounts and deposits abroad | VXUS and other US funds that own foreign stocks |
| Brokerage accounts abroad | Foreign stocks held at a US broker |
| Shares of foreign funds | IRAs and 401(k)s |
| A joint account with a parent or spouse | |
| For the FBAR: someone else's account you can direct under a power of attorney | |

> 🌍 **If your accounts stayed in your home country:**
> - Brokerage and savings accounts there follow the same rules as any other foreign account. Special tax-free accounts, such as a UK ISA or a Canadian TFSA, usually lose their tax-free status in the US.
> - **Pension accounts are a special case.** They go on the FBAR too, but a tax treaty may defer US tax on their growth and remove part of the fund reporting. For most holders of Canadian RRSPs and RRIFs the deferral is automatic. Check your treaty before you report that income or cash out.
> - **A frozen or blocked account still gets reported.** The FBAR exceptions don't include blocked accounts: the account is still yours. Ask a specialist how to value holdings that can't be traded.
> - Mutual funds and ETFs created there are foreign funds, so the next section applies to them.
> - Interest and dividends are income that a US resident shows on Form 1040, even if the money can't be moved. You may be able to defer blocked income, but that has its own rules.
> - If the bank or broker is under US blocking sanctions, a US resident generally can't deal with it without an OFAC license. Talk to a sanctions lawyer before any transfer.

### Foreign Funds: the Most Expensive Mistake

For a US resident, almost any fund created outside the US is a PFIC (Passive Foreign Investment Company). That covers Irish ETFs such as CSPX and VWRA, Canadian ETFs and European mutual funds.

```
What the default PFIC regime does (§1291):
├── Spreads your gain over all the years you held the fund
├── Taxes past years at that year's top rate (now 37%)
├── Adds interest, as if you had paid late
└── No 0/15/20% rates for long-term gains

An ordinary ETF created in the US (VTI, VXUS, BND):
└── None of this
```

- **Don't buy** foreign funds while you are a US resident. You can reach foreign markets through US ETFs such as VXUS.
- **Already own one?** Don't sell before you talk to a specialist: the sale itself triggers this calculation, and the choice of another regime depends on dates.
- **A small amount doesn't save you from the tax.** If all such funds are worth $25,000 or less at year end ($50,000 for a couple filing jointly), and there were no sales or unusually large payouts, you can skip part of the yearly report. When you sell, the regime still applies.
- Individual shares of ordinary foreign companies usually aren't PFICs.

### If You Never Filed These Forms

1. **Don't wait for a letter.** The IRS itself says to file a late FBAR as soon as possible, before it contacts you.
2. **Don't backfile by guesswork.** If you also left out the income from those accounts, you need a different route. For people whose mistake wasn't willful, there are the Streamlined Filing Compliance Procedures.
3. **Specialist first, forms second.** The penalty for Form 8938 is $10,000, plus up to $50,000 more if you still don't file after an IRS notice. For the FBAR it is up to ~$16,000 a year for a non-willful failure. Both apply even when no tax is due.

---

## Part 2. You Are in the US on a Student Visa

### Why the Usual Rules Don't Fit You

The main course says a resident pays 0, 15 or 20% on long-term gains. The non-resident section says the US usually doesn't tax gains on stocks. **For a student on F, J, M or Q, neither is usually true.**

```
Two different rules about 183 days:

Residency test:
└── A student's days DON'T count for 5 years → you're a nonresident

Rule on a nonresident's gains (§871(a)(2)):
├── Here ALL days in the country count
├── 183+ days in the year + you came for more than a year
└── → 30% of your net gain from selling stocks and ETFs
```

A tax treaty between your country and the US may lower the rate. The holding period doesn't matter: the 30% applies even to shares you held for three years.

### What It Costs

Selling VTI with a $10,000 long-term gain in 2027, single filer:

| Who sells | Rate | Tax |
|-----------|------|-----|
| Nonresident student, in the US all year | 30% | $3,000 |
| Resident with ordinary income | 15% | $1,500 |
| Resident with taxable income, gain included, up to $51,050 | 0% | $0 |

Brokers usually don't withhold this 30% and don't warn you about it. You work it out and pay it yourself: Form 1040-NR, Schedule NEC.

**Other income:**
- **US dividends**: 30%, or less under a treaty. The broker withholds it if it has your W-8BEN.
- **Interest on a deposit or savings account at a US bank**: usually free of US tax for a nonresident.

### What to Do

1. **Check your status every year.** In the sixth calendar year a student usually becomes a resident.
2. **Give your broker the right form:** W-8BEN while you are a nonresident, W-9 once you become a resident.
3. **File Form 8843 every year**, even with no income. It is how you show that your days don't count.
4. **Check your tax software.** Many programs only prepare Form 1040, and a nonresident needs Form 1040-NR.
5. **Buy and hold.** The 30% tax appears only when you sell. To rebalance, send new money to the fund that has fallen behind instead of selling the one that grew.
6. **If a sale can wait** until the year you become a resident, compare the tax: the usual 0, 15 or 20% rates apply then.

---

## When You Definitely Need a Specialist

- You own a foreign fund and want to sell it, or you have only just heard of PFICs.
- You haven't filed FBARs or reported foreign income for several years.
- You changed visa, status or country this year.
- Your accounts are in a country under sanctions.

Look for a CPA or Enrolled Agent with experience in international tax. A preparer who only does Form 1040 may not know these forms.

---

## 📚 Sources

- [IRS: FBAR](https://www.irs.gov/businesses/small-businesses-self-employed/report-of-foreign-bank-and-financial-accounts-fbar) — who files and when
- [IRS: Form 8938 and FBAR compared](https://www.irs.gov/businesses/comparison-of-form-8938-and-fbar-requirements) — what counts on each form
- [IRS: Form 8621 instructions](https://www.irs.gov/instructions/i8621) — foreign funds
- [IRS: gains of students and scholars](https://www.irs.gov/individuals/international-taxpayers/the-taxation-of-capital-gains-of-nonresident-alien-students-scholars-and-employees-of-foreign-governments) — the 183-day rule and the 30%
- [IRS Publication 519](https://www.irs.gov/publications/p519) — US tax guide for aliens
- [IRS: Streamlined Filing Compliance Procedures](https://www.irs.gov/individuals/international-taxpayers/streamlined-filing-compliance-procedures) — if you haven't filed before

---

[← Back to Course](/investing-course/en/) | [Non-US Residents](/investing-course/en/NON-RESIDENTS/) | [Taxes for Investors](/investing-course/en/module-04-taxes/)
