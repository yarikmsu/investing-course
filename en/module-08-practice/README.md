---
layout: default
title: "Module 8: Practice"
last_reviewed: 2026-12-25
parent: "Course Modules"
nav_order: 9
description: "Opening an account, first purchase, building a portfolio"
permalink: /module-08-practice/
---

# Module 8: Practical Guide

{% include reviewed.html %}

> **IMPORTANT: This is educational material, not financial advice.**
>
> **Investing involves risks. You can lose some or ALL of your invested money.**
>
> - S&P 500 dropped 57% (2008-2009), 34% (2020), 25% (2022)
> - Past results DO NOT guarantee future performance
> - Consult with a licensed financial professional (CFA/CFP) before investing

---

## What You'll Learn

| | |
|---|---|
| **Level** | Intermediate |
| **Time** | ~45 minutes |
| **Prerequisites** | [Modules 0-7](/investing-course/en/) (entire course) |

After completing this module, you'll be able to:
- Open a brokerage account step by step
- Make your first ETF purchase
- Build a portfolio from scratch
- Read tax forms (1099-DIV, 1099-B)
- Use tracking tools
- Avoid common beginner mistakes

---

> **Are you a non-US resident?** This module is oriented toward US residents. For non-residents, see:
> - **[NON-RESIDENTS](/investing-course/en/NON-RESIDENTS/)** — detailed guide on account opening, brokers, W-8BEN

---

## Lesson 8.1: Preparing to Invest

### Financial Checklist

```
Before you start investing, check:

☐ High-interest debts are paid off
   └── Credit cards, personal loans

☐ Emergency fund is created
   └── 3-6 months of expenses in savings account

☐ You have stable income
   └── Or another source for regular contributions

☐ Financial goals are defined
   └── Retirement, house, children's education

☐ You have basic knowledge (this course!)
   └── Understanding of risks and instruments

☐ Ready for long-term investing
   └── Minimum 5+ years, ideally 15+
```

### Defining Goals (SMART)

| Criterion | ❌ Bad Goal | ✅ Good Goal |
|-----------|------------|--------------|
| **S**pecific | "I want to be rich" | "Accumulate $500,000 for retirement" |
| **M**easurable | "I want more money" | "$1,000,000 by age 60" |
| **A**chievable | "$10M in 5 years with $1,000" | "$85k in 10 years at $500/mo" |
| **R**elevant | Disconnected from life | Connected to priorities |
| **T**ime-bound | "Someday" | "By 2045" |

### Calculating Required Investments

```
Future Value Formula:

FV = PMT × [((1 + r)^n - 1) / r]

Where:
FV — future value
PMT — monthly contribution
r — monthly return rate
n — number of months

Example:
Goal: $1,000,000 in 30 years
Return: 7% annually (0.5833% monthly = 7%/12)

$1,000,000 = PMT × [((1.0058)^360 - 1) / 0.0058]
$1,000,000 = PMT × 1,219.97
PMT = $820/month

You need to invest ~$820/month!
```

> ⚠️ **$1,000,000 in 30 years is not a million in today's money.** At 2.5% annual
> inflation it buys what about $477,000 buys now. If you need a million in today's
> money, plan on roughly double the contribution, or a longer horizon.

---

## Lesson 8.2: Opening an Account Step by Step

### For US Residents

```
Step 1: Choose a broker
├── Recommendation: Fidelity, Schwab, or Vanguard
├── All offer zero commissions
└── Excellent mobile apps

Step 2: Gather documents
├── Social Security Number (SSN)
├── Driver's license or ID
├── Employer information
└── Bank account details

Step 3: Complete online application
├── Personal information
├── Financial information
├── Investment experience
├── Tax information
└── Choose account type (Taxable, IRA, Roth IRA)

Step 4: Fund your account
├── ACH transfer (2-3 days, free)
├── Wire transfer (same day, may have fee)
└── Check

Step 5: Set up automatic investments
├── Automatic transfer from bank
├── Automatic ETF/fund purchases (some brokers: mutual funds only)
└── DRIP (dividend reinvestment)
```

### For Non-US Residents

> **Detailed guide:** [NON-RESIDENTS](/investing-course/en/NON-RESIDENTS/) — detailed instructions on brokers, W-8BEN, taxes, and Irish ETFs for non-residents.

```
Step 1: Choose a broker
├── Interactive Brokers — best choice
├── Firstrade — alternative
└── Check availability in your country

Step 2: Gather documents
├── Passport
├── Proof of address (utility bill)
├── Tax ID from your country
└── W-8BEN form (completed online)

Step 3: Complete online application
├── More complex verification process
├── May take several days
└── Video call verification possible

Step 4: Fund your account
├── International wire transfer
├── Currency conversion to USD
└── Consider transfer fees

Step 5: Complete W-8BEN form
├── Critical for reducing taxes!
├── Valid through the end of the 3rd calendar year after signing
└── Needs to be renewed
```

---

## Lesson 8.3: Your First Stock Purchase

### ⚙️ Important Settings BEFORE Your First Purchase

**Cost Basis Method:**

```
Methods:
├── FIFO (First In, First Out) — default
│   └── Oldest shares sold first
├── LIFO (Last In, First Out)
│   └── Newest shares sold first
├── SpecID (Specific Identification) — RECOMMENDED
│   └── You choose specific lots when selling
└── Average Cost — mutual funds and DRIP shares

Why SpecID is better:
├── Can select lots with maximum loss (TLH)
├── Can select lots with minimum gain
└── Maximum control over taxes
```

> 💡 **Action:** Go to Settings → Tax Lot Method → select "Specific Identification"

> 📌 **Precision when selecting lots:**
> - **Choose the specific lots when you place the sell order** (IRS Pub. 550: you must identify the shares at the time of sale; the written confirmation can arrive later). Confirm promptly — some brokers don't allow post-trade lot changes, and if you don't specify in time the default method (usually FIFO) locks in and generally can't be undone.
> - **Covered vs noncovered.** Brokers are only required to report cost basis to the IRS for "covered" shares: stocks acquired 2011+, mutual funds and DRIP shares 2012+. For older "noncovered" shares the broker may not report basis, and you must track it yourself.
> - **Average Cost isn't just for funds.** Average cost is also available for DRIP (dividend-reinvestment) shares. Once you sell using average cost, switching methods for that holding is restricted and hard to revoke.

**DRIP (Dividend Reinvestment Plan):**

```
Enable DRIP?

✅ Pros:
├── Automatic compound growth
├── No need to remember to reinvest
└── Fractional share purchases

⚠️ Cons in Taxable Account:
├── Dividends are taxed (even when reinvested!)
├── Many small lots complicate tracking
├── Harder to do Tax-Loss Harvesting
└── Many lines on 1099-B

Recommendation:
├── In IRA/401(k): enable DRIP ✅
└── In Taxable: consider manual reinvestment
```

> 💡 **Action:** Check DRIP settings in Dividends → Reinvestment

### Step-by-Step Instructions

```
1. Log into your brokerage account

2. Find the asset you want
   ├── Enter ticker (e.g., VTI)
   └── Or name (Vanguard Total Stock)

3. Click "Trade" or "Buy"

4. Fill out the order:
   ├── Action: Buy
   ├── Quantity: number of shares OR dollar amount
   ├── Order Type: Limit (recommended) — see below
   ├── Time in Force: Day (order valid for one day)
   └── Account: select the right account

   💡 Order Type:
   ├── Limit: set price 0.1-0.2% above current
   │   └── Protection from poor execution
   ├── Market: only for VOO/VTI/SPY mid-day
   │   └── Avoid at open (9:30) and close (4:00)
   └── Why Limit is better: during volatility, Market
       orders can execute at unfavorable prices

5. Review details
   ├── Total cost
   ├── Commission (should be $0 for most)
   └── Estimated price

6. Confirm order
   └── "Review" → "Submit"

7. Check execution
   ├── For Market Order — instant
   └── For Limit Order — may take time
```

### Purchase Example

```
You want to invest $5,000 in VTI

Let's say VTI trades at $250

Option 1: Buy whole shares
├── $5,000 / $250 = 20 shares
├── Remaining: $0
└── Works for most brokers

Option 2: Fractional shares
├── Fidelity, Schwab: can buy exactly $5,000
├── You'll get: 20.00 shares
└── Entire amount invested
```

### What to Do After Purchase

```
✓ Check position in your portfolio
✓ Set up DRIP (dividend reinvestment)
✓ Record purchase for your records
✓ Set reminder for next purchase

✗ DON'T check the price every hour
✗ DON'T panic at small fluctuations
✗ DON'T sell at the first drop
```

---

## Lesson 8.4: Building a Portfolio from Scratch

### Example: Beginner Portfolio (30 years old)

```
Capital: $10,000
Monthly investments: $500
Goal: Retirement in 30 years
Course portfolio: 110 - 30 = 80% stocks

Allocation:
├── VTI (US Total Stock): 60% = $6,000
├── VXUS (International): 20% = $2,000
└── BND (Bonds): 20% = $2,000

Actions (fractional shares, December 2026 prices):
Month 1:
├── Buy VTI: $6,000 ≈ 16.7 shares at $359
├── Buy VXUS: $2,000 ≈ 25.8 shares at $77.5
└── Buy BND: $2,000 ≈ 28.3 shares at $70.7

Monthly ($500):
├── VTI: $300 (60%)
├── VXUS: $100 (20%)
└── BND: $100 (20%)
```

### Example: Pre-Retirement Portfolio (60 years old)

```
Capital: $200,000
Monthly investments: $1,000
Goal: Retirement in 5-7 years
Course portfolio: 110 - 60 = 50% stocks

Allocation:
├── VTI (US Total Stock): 40% = $80,000
├── VXUS (International): 10% = $20,000
└── BND (US Bonds): 50% = $100,000

Monthly ($1,000):
├── VTI: $400
├── VXUS: $100
└── BND: $500
```

### Example: Dividend Portfolio for Passive Income

```
Capital: $100,000
Goal: Maximum passive income
Profile: Moderate income

Allocation:
├── SCHD (US Dividend): 40% = $40,000
├── VYM (High Dividend Yield): 25% = $25,000
├── VNQ (Real Estate): 15% = $15,000
├── VIGI (Int'l Dividend): 10% = $10,000
└── BND (Bonds): 10% = $10,000

Expected annual income:
├── SCHD: $40,000 × 3.5% = $1,400
├── VYM: $25,000 × 3.0% = $750
├── VNQ: $15,000 × 4.0% = $600
├── VIGI: $10,000 × 2.5% = $250
├── BND: $10,000 × 4.4% = $440
└── Total: ~$3,440/year (~$287/month)
```

> ⚠️ **A note on the dividend tilt.** A dividend tilt is not inherently better than a total-return approach (total return = price appreciation + dividends). In a taxable account it is also less tax-efficient, because it forces taxable distributions — which is exactly the account where a yield-focused investor is most likely to hold it. Dividends are convenient, but weigh the taxes and the total return.

---

## Lesson 8.5: Monitoring and Adjustment

### Regular Actions

```
Monthly:
├── Regular investment (automatic)
└── Quick check that everything works

Quarterly:
├── Check asset allocation
├── Assess if rebalancing needed
└── Tax planning (for taxable account)

Annually:
├── Full portfolio review
├── Rebalance if needed
├── Assess progress toward goals
├── Adjust contributions
└── Tax reporting
```

### When to Rebalance

```
Triggers for rebalancing:

1. Deviation more than 5% from target
   Example: target 70/30, became 78/22 → rebalance

2. One year since last rebalancing

3. Significant life situation change
   ├── Job change
   ├── Marriage/divorce
   ├── Birth of child
   └── Approaching retirement
```

### Tracking Results

```
What to track:
├── Total portfolio value
├── Returns (for year, since inception)
├── Comparison to benchmark
├── Dividends received
└── Progress toward goals

Tools:
├── Broker app
├── Empower (free) — empower.com
├── Google Sheets / Excel
└── Specialized apps

⚠️ Don't obsess over short-term results!
```

---

## Lesson 8.6: Useful Tools and Calculators

### Online Calculators

```
Compound Interest Calculator:
├── investor.gov/financial-tools-calculators/calculators/compound-interest-calculator
├── Official SEC calculator
└── Shows investment growth over time

Portfolio Visualizer:
├── portfoliovisualizer.com
├── Portfolio backtesting
├── Strategy comparison
├── Monte Carlo simulations
└── Asset allocation analysis

Example using Portfolio Visualizer:
1. Go to portfoliovisualizer.com/backtest-portfolio
2. Enter: VTI 60%, VXUS 20%, BND 20%
3. Set period (e.g., 2010-2024)
4. Click "Analyze Portfolios"
5. View returns, volatility, drawdowns
```

### Retirement Calculators

```
Firecalc.com:
├── Retirement scenario simulations
├── Based on historical data
└── Shows probability of plan success

cFIREsim:
├── cfiresim.com
├── More flexible settings
├── Social Security, pensions
└── Various withdrawal strategies

4% Rule Calculator:
├── Capital × 4% = safe annual withdrawal
├── $1,000,000 × 4% = $40,000/year
└── Or: needed income × 25 = required capital
```

> ⚠️ **4% is not a guarantee — it's a guideline.** The rule comes from historical US-market backtests (the Trinity study and William Bengen's work) and assumes a ~30-year horizon. It is vulnerable to sequence-of-returns risk (a steep drop in the early withdrawal years). More cautious modern estimates land around 3.3–3.7%, and non-US (global) historical data showed higher failure rates.
>
> The formula also ignores tax: if your savings are in a Traditional IRA or 401(k), you need more: about 14% for a single person who spends $80,000 a year. Example in the [FAQ, question 23](/investing-course/en/FAQ/).
>
> 📖 More: [ADVANCED](/investing-course/en/ADVANCED/)

### Free Tracking Apps

```
Empower (formerly Personal Capital):
├── empower.com
├── Aggregation of all accounts
├── Asset allocation analysis
├── Fee Analyzer — find hidden fees
└── Free (monetized through consulting)

Stock Events:
├── Dividend tracking
├── Payment calendar
└── iOS and Android

Yahoo Finance:
├── finance.yahoo.com
├── Portfolio tracking
├── News and analysis
└── Free
```

---

## Lesson 8.7: How to Read Tax Forms

### Form 1099-DIV (Dividends)

```
Received in January-February for the previous year

Key fields:
┌─────────────────────────────────────────────────┐
│ Box 1a: Total ordinary dividends                │
│         Total dividend amount                   │
│         → The full amount; Box 1b is part of it │
├─────────────────────────────────────────────────┤
│ Box 1b: Qualified dividends                     │
│         Qualified dividends                     │
│         → Preferential rate 0/15/20%            │
├─────────────────────────────────────────────────┤
│ Box 2a: Total capital gain distributions        │
│         Capital gain distributions              │
│         → Long-term rate                        │
├─────────────────────────────────────────────────┤
│ Box 4: Federal income tax withheld              │
│        Withheld federal tax                     │
│        → Usually $0 (24% backup withholding     │
│          if TIN issues)                         │
│        → Non-residents get Form 1042-S, not     │
│          1099-DIV (tax withheld in Box 7a)      │
├─────────────────────────────────────────────────┤
│ Box 7: Foreign tax paid                         │
│        Foreign tax (for VXUS, etc.)             │
│        → Can claim tax credit                   │
└─────────────────────────────────────────────────┘

Example:
Box 1a: $1,500 (total dividends)
Box 1b: $1,200 (of which qualified)
Box 7: $45 (foreign tax)

Tax: $1,200 × 15% = $180, minus $45 credit = $135
Remaining $300 × your ordinary rate
```

### Form 1099-B (Securities Sales)

```
Received if you sold stocks/ETFs

Key fields:
┌─────────────────────────────────────────────────┐
│ Box 1d: Proceeds (sale proceeds)                │
├─────────────────────────────────────────────────┤
│ Box 1e: Cost basis (purchase cost)              │
├─────────────────────────────────────────────────┤
│ Box 1g: Wash-sale loss disallowed (adj.)        │
│         Gain/loss → computed on Form 8949       │
├─────────────────────────────────────────────────┤
│ Box 1b: Date acquired (purchase date)           │
├─────────────────────────────────────────────────┤
│ Box 1c: Date sold (sale date)                   │
│         If held >1 year = long-term             │
│         If held 1 year or less = short-term     │
└─────────────────────────────────────────────────┘

Example:
Bought VTI for $5,000 in January 2024
Sold for $6,500 in March 2026 (>1 year)

Box 1d: $6,500 (proceeds)
Box 1e: $5,000 (cost basis)
Box 1g: $0 (wash-sale loss disallowed — N/A here)
Gain = 1d − 1e = $1,500 (long-term, computed on Form 8949)

Tax: $1,500 × 15% = $225 (if income $49,451-$545,500, single, 2026)
```

### Brokerage Statement

```
What to look for in monthly/quarterly statement:

Account Summary:
├── Beginning value — value at period start
├── Ending value — value at period end
├── Net change — change (profit/loss)
└── Deposits/Withdrawals — additions/removals

Holdings (Positions):
├── Symbol — asset ticker
├── Quantity — number of shares
├── Price — current price
├── Market value — market value
├── Cost basis — purchase cost
├── Unrealized G/L — unrealized profit/loss
└── % of portfolio — portfolio percentage

Income:
├── Dividends — dividends received
├── Interest — interest
└── Distributions — distributions

Activity:
├── Buys — purchases
├── Sells — sales
├── Dividends received — dividends received
└── Dividend reinvestment — reinvestment
```

### Tax Calculation Example

```
During the year you received:
├── Qualified dividends: $2,000
├── Non-qualified dividends: $300
├── Long-term capital gain: $1,500
├── Short-term capital gain: $200
└── Foreign tax paid: $60

Income: $80,000 (22% ordinary rate, 15% preferential)

Calculation:
Qualified dividends: $2,000 × 15% = $300
Non-qualified: $300 × 22% = $66
Long-term gain: $1,500 × 15% = $225
Short-term gain: $200 × 22% = $44

Total before credits: $635
Minus Foreign Tax Credit: $60
Tax owed: $575
```

---

## Lesson 8.8: Checklists and Templates

### Account Opening Checklist

```
☐ Broker selected
☐ Documents gathered
☐ Application completed
☐ Verification passed
☐ Account funded
☐ Automatic transfers set up
☐ W-8BEN completed (for non-residents)
☐ DRIP enabled
☐ Two-factor authentication set up
☐ Credentials saved in secure location
```

### First Investment Checklist

```
☐ Asset allocation determined
☐ ETFs/funds selected
☐ Amounts calculated for each asset
☐ Orders placed
☐ Execution verified
☐ Regular purchases set up
☐ Details recorded for reporting
```

### Annual Checklist

```
January:
☐ Check IRA/401k limits for new year
☐ Plan annual contributions

April:
☐ Tax return (for US)
☐ IRA contribution for previous year (before April 15)

October-December:
☐ Tax-loss harvesting
☐ Rebalancing
☐ Planning for next year
☐ Review progress toward goals
```

### Investment Plan Template

```
INVESTMENT PLAN

Name: _____________________
Date: _____________________

GOALS:
1. _____________________  Timeline: ___ Amount: ___
2. _____________________  Timeline: ___ Amount: ___
3. _____________________  Timeline: ___ Amount: ___

RISK PROFILE: ☐ Conservative ☐ Moderate ☐ Aggressive

ASSET ALLOCATION:
US Stocks: ____%
International Stocks: ____%
Bonds: ____%
Other: ____%

SELECTED ETFs:
1. _____ : ____%
2. _____ : ____%
3. _____ : ____%
4. _____ : ____%

REGULAR CONTRIBUTIONS:
Amount: $_____ Frequency: _____

REBALANCING:
Frequency: _____ Deviation threshold: ____%

IF MARKET DROPS 20%+:
_________________________________

SIGNATURE: ___________________
```

---

## Lesson 8.9: Common Mistakes and How to Avoid Them

### Top 10 Beginner Mistakes

```
1. Investing without an emergency fund
   ✗ Will have to sell at a bad time
   ✓ First 3-6 months of expenses in cash

2. Trying to time the market
   ✗ "I'll wait until it drops"
   ✓ Invest regularly, time in market matters more

3. Lack of diversification
   ✗ Everything in one stock or sector
   ✓ Broad index ETFs

4. Panic selling during drops
   ✗ Selling at the bottom
   ✓ Follow your plan: keep contributing and rebalance

5. Chasing returns
   ✗ "This stock went up 500%!"
   ✓ Past returns don't guarantee future performance

6. Trading too frequently
   ✗ Constant buying/selling
   ✓ Commissions and taxes eat into profits

7. Ignoring fees
   ✗ Expensive actively managed funds
   ✓ Expense ratio matters enormously

8. No plan
   ✗ Emotional decisions
   ✓ Written plan and discipline

9. Trying to beat the market
   ✗ Stock picking without experience
   ✓ Index investing

10. Delaying the start
    ✗ "I'll start when I have more money"
    ✓ Time is the main factor, start now!
```

---

## Final Practical Assignment

### Create Your Investment Plan

1. **Assess your current situation**:
   - Do you have an emergency fund?
   - Do you have high-interest debt?
   - What regular income can you invest?

2. **Define your goals**:
   - When do you plan to retire?
   - What capital do you want to accumulate?
   - Any intermediate goals?

3. **Determine your risk profile**:
   - Answer the questions from Module 7
   - Choose asset allocation

4. **Select your instruments**:
   - Which ETFs will you use?
   - In what proportions?

5. **Choose a broker**:
   - Which one fits your situation?
   - What type of account will you open?

6. **Create an action plan**:
   - When will you open the account?
   - How much will you invest initially?
   - How much will you invest regularly?

7. **Fill out the investment plan template**:
   - Print and sign it
   - Keep it in a visible place

---

## Congratulations on Completing the Course!

You've learned:
- The basics of the American stock market
- All major investment instruments
- Brokerage accounts and taxation
- Investment strategies
- ETFs and portfolio building
- Risk management and psychology
- Practical skills

### Next Steps

```
1. Open a brokerage account (if you haven't already)
2. Make your first investment
3. Set up automatic contributions
4. Stick to your plan
5. Keep learning

Recommended books:
├── "The Bogleheads' Guide to Investing"
├── "A Random Walk Down Wall Street" — Burton Malkiel
├── "The Little Book of Common Sense Investing" — John Bogle
└── "The Psychology of Money" — Morgan Housel

Useful resources:
├── bogleheads.org — passive investing forum
├── investopedia.com — financial dictionary
└── portfoliovisualizer.com — portfolio analysis
```

---

## Final Course Test

**Quick self-check (4 sample questions).** This scored widget is a short warm-up — the full 30-question final test is right below it, and completing this sample doesn't mean you've finished the final test.

<div id="ic-quiz-root"></div>

<script type="application/json" id="ic-quiz-data">
{
  "questions": [
    {
      "q": "What conditions should be met before you start investing?",
      "options": ["High-interest debts paid off, emergency fund created, goals defined", "Real estate bought and a business opened", "A finance degree obtained", "$1,000,000 already saved"],
      "correct": 0,
      "explain": "Before starting, pay off expensive debt, build a 3-6 month emergency fund, and define your financial goals."
    },
    {
      "q": "How much do you need to invest monthly to accumulate $1,000,000 in 30 years at 7% annual return?",
      "options": ["~$200/month", "~$820/month", "~$3,000/month", "~$5,000/month"],
      "correct": 1,
      "explain": "About $820 per month at a 7% average annual return over a 30-year horizon."
    },
    {
      "q": "What is the main principle of the Bogleheads philosophy?",
      "options": ["Active trading for maximum profit", "Timing the market on news", "Passive index investing with low fees", "Investing only in IPOs"],
      "correct": 2,
      "explain": "Bogleheads is passive index investing with low fees, following the buy the market and hold approach."
    },
    {
      "q": "What portfolio suits a beginner 30-year-old investor?",
      "options": ["100% in a single stock", "100% bonds", "50% crypto, 50% gold", "60% VTI, 20% VXUS, 20% BND"],
      "correct": 3,
      "explain": "110 minus 30 = 80% stocks (VTI and VXUS) and 20% bonds (BND)."
    }
  ]
}
</script>

<details>
<summary markdown="span"><b>Question 1:</b> What three conditions should be met before you start investing?</summary>

**Answer:**
1. High-interest debts paid off (credit cards)
2. Emergency fund created (3-6 months of expenses)
3. Financial goals and investment horizon defined

</details>

<details>
<summary markdown="span"><b>Question 2:</b> How much do you need to invest monthly to accumulate $1,000,000 in 30 years at 7% annual return?</summary>

**Answer:** Approximately $820/month. Formula: $1,000,000 ÷ 1219.97 (multiplier for 30 years at 7%) = ~$820.

</details>

<details>
<summary markdown="span"><b>Question 3:</b> What simple portfolio is suitable for a beginner 30-year-old investor?</summary>

**Answer:**
- VTI (US Stocks): 60%
- VXUS (International Stocks): 20%
- BND (Bonds): 20%

The stock share follows "110 minus age": 80%. Simpler, but without international stocks: 80% VTI + 20% BND.

</details>

<details>
<summary markdown="span"><b>Question 4:</b> Name 3 of the most common beginner investor mistakes.</summary>

**Answer:** (any 3 from the list)
1. Investing without an emergency fund
2. Trying to time the market
3. Lack of diversification
4. Panic selling during drops
5. Chasing returns
6. Trading too frequently
7. No plan
8. Delaying the start of investing

</details>

<details>
<summary markdown="span"><b>Question 5:</b> What is the main principle of the Bogleheads philosophy?</summary>

**Answer:** Passive index investing with low fees. "Buy the market and hold." Time in the market is more important than timing the market. 2-4 ETFs are enough for a complete portfolio.

</details>

<details>
<summary markdown="span"><b>Question 6:</b> What should you do immediately after your first ETF purchase?</summary>

**Answer:**
1. Check the position in your portfolio
2. Set up DRIP (dividend reinvestment)
3. Set up automatic regular purchases
4. DON'T check the price every hour and DON'T panic at fluctuations

</details>

<details>
<summary markdown="span"><b>Question 7:</b> What size emergency fund is recommended before starting to invest?</summary>

**Answer:** 3-6 months of expenses in a savings account. For self-employed or unstable income — up to 12 months.

</details>

<details>
<summary markdown="span"><b>Question 8:</b> What's the difference between NYSE and NASDAQ?</summary>

**Answer:**
- NYSE — oldest exchange (1792), physical trading floor, largest traditional companies
- NASDAQ — electronic exchange (1971), focus on technology companies
- Both are regulated by the SEC and equally reliable

</details>

<details>
<summary markdown="span"><b>Question 9:</b> What is the S&P 500?</summary>

**Answer:** An index of the 500 largest US public companies by market capitalization. Covers ~80% of the US market. Main benchmark for evaluating investment results.

</details>

<details>
<summary markdown="span"><b>Question 10:</b> What's the difference between a stock and a bond?</summary>

**Answer:**
- Stock = ownership share in a company. High risk, high potential return.
- Bond = debt. You lend money and receive interest. Lower risk, lower return.

</details>

<details>
<summary markdown="span"><b>Question 11:</b> What is an ETF and why is it popular?</summary>

**Answer:** Exchange-Traded Fund — a fund that trades on an exchange like a stock. Popular because of: low fees (from 0.03%), instant diversification, liquidity, tax efficiency.

</details>

<details>
<summary markdown="span"><b>Question 12:</b> What does Expense Ratio 0.03% mean?</summary>

**Answer:** Annual fund fee. 0.03% = $3 per year for every $10,000 invested. Automatically deducted from the fund's value.

</details>

<details>
<summary markdown="span"><b>Question 13:</b> What's the difference between Traditional IRA and Roth IRA?</summary>

**Answer:**
- Traditional IRA: contributions reduce taxes now, you pay tax on withdrawal
- Roth IRA: contributions from after-tax income, withdrawal is tax-free
- Roth is better if you expect higher taxes in the future

</details>

<details>
<summary markdown="span"><b>Question 14:</b> What is the IRA contribution limit for 2026 and 2027?</summary>

**Answer:** $7,500 per year ($8,600 for age 50+). The limit is combined for Traditional and Roth IRA.

</details>

<details>
<summary markdown="span"><b>Question 15:</b> What's the advantage of 401(k) over IRA?</summary>

**Answer:**
- Higher limit: $25,500 in 2027 (vs $7,500 for IRA)
- Employer matching — free money from employer
- Automatic payroll deductions

</details>

<details>
<summary markdown="span"><b>Question 16:</b> What is the tax rate on qualified dividends?</summary>

**Answer:** 0%, 15%, or 20% depending on income. For most people — 15%. This is lower than the ordinary income tax rate.

</details>

<details>
<summary markdown="span"><b>Question 17:</b> What is Dollar-Cost Averaging (DCA)?</summary>

**Answer:** Regular investing of a fixed amount regardless of market price. Reduces the risk of buying at the peak. Example: $500 every month.

</details>

<details>
<summary markdown="span"><b>Question 18:</b> Why is passive investing usually better than active?</summary>

**Answer:** ~90% of active funds underperform the index over 15+ years. Reasons: high fees, trading costs, taxes, human errors.

</details>

<details>
<summary markdown="span"><b>Question 19:</b> What's the difference between VTI and VOO?</summary>

**Answer:**
- VTI — entire US market (~3,500 companies), including small/mid-cap
- VOO — only S&P 500 (500 largest)
- Returns are very similar, VTI has slightly more diversification

</details>

<details>
<summary markdown="span"><b>Question 20:</b> When should you rebalance your portfolio?</summary>

**Answer:**
1. When deviation exceeds 5% from target allocation
2. Once a year by calendar
3. When there are significant life situation changes

</details>

<details>
<summary markdown="span"><b>Question 21:</b> What is sequence of returns risk?</summary>

**Answer:** The risk of getting low returns in the first years after retirement. A market drop during active withdrawals can deplete the portfolio faster.

</details>

<details>
<summary markdown="span"><b>Question 22:</b> What is FOMO and why is it dangerous?</summary>

**Answer:** Fear Of Missing Out — fear of missing profits. Dangerous because it makes you buy at the peak after a rise, ignoring risks.

</details>

<details>
<summary markdown="span"><b>Question 23:</b> How does the Rule of 72 help investors?</summary>

**Answer:** 72 ÷ return = years to double capital. Example: 72 ÷ 7% = ~10 years. Helps quickly estimate investment growth.

</details>

<details>
<summary markdown="span"><b>Question 24:</b> What is W-8BEN form and who needs it?</summary>

**Answer:** A form for non-US residents to reduce dividend tax from 30% to your country's treaty rate (most often 15%; some countries, even with a treaty, get no reduction). Valid through the end of the third calendar year after you sign it.

</details>

<details>
<summary markdown="span"><b>Question 25:</b> What is DRIP?</summary>

**Answer:** Dividend Reinvestment Plan — automatic reinvestment of dividends into purchasing additional shares. Increases the compound interest effect.

</details>

<details>
<summary markdown="span"><b>Question 26:</b> What is the maximum loss you can deduct from taxes annually?</summary>

**Answer:** $3,000 net investment losses can be deducted against ordinary income. The remainder carries forward to future years.

</details>

<details>
<summary markdown="span"><b>Question 27:</b> What is the wash sale rule?</summary>

**Answer:** A rule prohibiting loss deduction if you bought the same or substantially identical asset within 30 days before or after the sale.

</details>

<details>
<summary markdown="span"><b>Question 28:</b> How many ETFs are enough for a diversified portfolio?</summary>

**Answer:** 2-4 ETFs. For example: VTI (US stocks) + VXUS (international) + BND (bonds). Or simply VT (whole world).

</details>

<details>
<summary markdown="span"><b>Question 29:</b> What is the 4% rule?</summary>

**Answer:** A planning rule of thumb: withdrawing 4% of the portfolio per year historically survived ~30 years in US-market backtests — a useful guideline, NOT a guarantee (sequence-of-returns risk; more cautious estimates are ~3.3–3.7%). $1M × 4% = $40,000/year.

</details>

<details>
<summary markdown="span"><b>Question 30:</b> Why is "time in the market" more important than "timing the market"?</summary>

**Answer:** Missing even a few of the market's best days drastically reduces returns. It's impossible to predict those days. Staying invested consistently is statistically more profitable.

</details>

**Results:**
- 25-30 correct: Excellent! You're ready to start investing!
- 18-24 correct: Good, but re-read weak topics
- 10-17 correct: Go through the course again
- 0-9 correct: Start from Module 0

---

> **Remember**: The best time to plant a tree was 20 years ago. The second best time is now. The same is true for investing.

**Good luck with your investing!**

---

## 📚 Additional Reading

### Books for Getting Started

| Book | Author | About |
|------|--------|-------|
| **"The Simple Path to Wealth"** | JL Collins | Step-by-step guide to financial independence |
| **"The Bogleheads' Guide to Investing"** | Larimore, Lindauer, LeBoeuf | Practical index investing guide |
| **"If You Can"** | William Bernstein | Free 16-page booklet for beginners |

### Investor Communities

- [Bogleheads Forum](https://www.bogleheads.org/forum/) — largest passive investing community
- [r/personalfinance](https://reddit.com/r/personalfinance) — Reddit personal finance community
- [r/Bogleheads](https://reddit.com/r/Bogleheads) — Reddit community for Bogle followers

### Tools to Get Started

- [Portfolio Visualizer](https://www.portfoliovisualizer.com/) — portfolio backtesting
- [Empower](https://www.empower.com/) — free portfolio tracker
- [Fidelity Full View](https://www.fidelity.com/go/full-view) — account aggregator

---

[← Module 7](/investing-course/en/module-07-risk-psychology/) | [Back to Home](/investing-course/en/) · [📖 Glossary](/investing-course/en/GLOSSARY/)
