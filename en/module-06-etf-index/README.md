---
layout: default
title: "Module 6: ETFs"
last_reviewed: 2026-12-25
parent: "Course Modules"
nav_order: 7
description: "All about ETFs: VOO, VTI, QQQ, SPY. Model portfolios"
permalink: /module-06-etf-index/
---

# Module 6: ETFs and Index Funds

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
| **Time** | ~30 minutes |
| **Prerequisites** | [Module 5](/investing-course/en/module-05-strategies/) |

After completing this module, you'll be able to:
- Deeply understand how ETFs work
- Select ETFs by key criteria (ER, AUM, tracking)
- Compare popular ETFs (VOO, VTI, QQQ, VT)
- Build model portfolios from 2-4 ETFs
- Understand when and how to rebalance

---

## Lesson 6.1: Deep Dive into ETFs

### How an ETF Works

```
ETF Structure:
┌─────────────────────────────────────────────┐
│                    ETF                       │
│  ┌─────────┬─────────┬─────────┬─────────┐  │
│  │  NVDA   │  AAPL   │  MSFT   │  AMZN   │  │
│  │  7.9%   │  7.0%   │  5.1%   │  4.1%   │  │
│  └─────────┴─────────┴─────────┴─────────┘  │
│  ┌─────────┬─────────┬─────────┬─────────┐  │
│  │  GOOGL  │  META   │  TSLA   │  ...    │  │
│  │  3.4%   │  2.1%   │  1.9%   │  ~68%   │  │
│  └─────────┴─────────┴─────────┴─────────┘  │
└─────────────────────────────────────────────┘
          │
          ▼
   1 ETF share = ownership in all companies
```

### Creation/Redemption Mechanism

```
ETF Uniqueness:

Authorized Participants (AP):
├── Large institutional investors
├── Can create and redeem ETF shares
└── Keep price close to NAV

Creation Process:
1. AP buys basket of stocks
2. Transfers it to ETF provider
3. Receives new ETF shares
4. Sells them on exchange

This ensures:
├── Accurate index tracking
├── Low spreads
├── Tax efficiency
└── High liquidity
```

### NAV and Market Price

```
NAV (Net Asset Value):
├── True value of fund assets
├── Calculated daily
└── = (Asset Value - Liabilities) / Shares

Market Price:
├── Price on exchange
├── Can differ from NAV
└── Premium (above NAV) / Discount (below NAV)

For large ETFs (VOO, SPY):
└── Difference usually <0.05%

For niche ETFs:
└── Difference can be significant
```

---

## Lesson 6.2: Best ETFs by Category

### Broad US Market

| Ticker | Provider | Expense Ratio | Description |
|--------|----------|---------------|-------------|
| VTI | Vanguard | 0.03% | Entire US market (~3,500 stocks) |
| ITOT | iShares | 0.03% | Entire US market |
| SPTM | SPDR | 0.03% | Entire US market |

> ℹ️ AUM (assets under management) for every fund listed here is far above the >$1B reliability threshold. Exact figures go stale quickly — verify current values on [etf.com](https://www.etf.com) when needed.

### S&P 500

| Ticker | Provider | Expense Ratio | 10yr Return* | 20yr Return* |
|--------|----------|---------------|--------------|--------------|
| VOO | Vanguard | 0.03% | ~12.5%/yr | ~10.5%/yr |
| SPY | SPDR | 0.09% | ~12.5%/yr | ~10.5%/yr |
| IVV | iShares | 0.03% | ~12.5%/yr | ~10.5%/yr |

*Historical average annual return of the S&P 500 (with dividend reinvestment), shown for illustration. These are past results, not expected future returns. All three funds track the same index, so their returns are virtually identical. Figures are approximate (as of early 2025) — verify current values.

### NASDAQ-100

| Ticker | Provider | Expense Ratio | Description |
|--------|----------|---------------|-------------|
| QQQ | Invesco | 0.18% | Original NASDAQ-100 |
| QQQM | Invesco | 0.15% | Mini version, cheaper |

### International

| Ticker | Provider | Expense Ratio | Description |
|--------|----------|---------------|-------------|
| VXUS | Vanguard | 0.05% | Entire world ex-US |
| VEA | Vanguard | 0.03% | Developed markets ex-US |
| VWO | Vanguard | 0.06% | Emerging markets |
| VT | Vanguard | 0.06% | Entire world including US |
| IEFA | iShares | 0.07% | Developed markets ex-US |
| IEMG | iShares | 0.09% | Emerging markets |

### Bonds

| Ticker | Provider | Expense Ratio | Description |
|--------|----------|---------------|-------------|
| BND | Vanguard | 0.03% | All US bonds |
| AGG | iShares | 0.03% | All US bonds |
| BNDX | Vanguard | 0.07% | International bonds |
| TIP | iShares | 0.19% | Inflation-protected |
| SHY | iShares | 0.15% | Short Treasury (1-3 yr) |
| TLT | iShares | 0.15% | Long Treasury (20+ yr) |

### Sector

| Ticker | Sector | Expense Ratio |
|--------|--------|---------------|
| XLK | Technology | 0.08% |
| XLF | Financials | 0.08% |
| XLV | Healthcare | 0.08% |
| XLE | Energy | 0.08% |
| XLY | Consumer Discretionary | 0.08% |
| XLRE | Real Estate | 0.08% |
| XLI | Industrials | 0.08% |
| XLC | Communications | 0.08% |
| XLU | Utilities | 0.08% |
| XLP | Consumer Staples | 0.08% |
| XLB | Materials | 0.08% |

---

## Lesson 6.3: How to Choose an ETF

### Selection Checklist

```
1. Expense Ratio
   ├── Lower is better
   ├── For index ETFs: <0.10%
   └── 0.5% difference over 30 years = tens of thousands of dollars

2. AUM (Assets Under Management)
   ├── Larger = better liquidity
   ├── Minimum: $100M
   └── Preferred: >$1B

3. Tracking Error
   ├── How closely it follows the index
   └── Smaller = better

4. Bid-Ask Spread
   ├── Difference between buy and sell price
   ├── Narrow spread = low transaction costs
   └── For popular ETFs: <$0.05

5. Provider
   ├── Vanguard, iShares, SPDR — reliable
   └── Reputation and track record matter

6. Tax Efficiency
   ├── ETFs usually more efficient than mutual funds
   └── Consider distributions
```

> 📖 Why a mutual fund can leave you a tax bill when you sold nothing: [Module 4, taxes](/investing-course/en/module-04-taxes/)

### 💰 Calculator: How Fees Eat Returns

Investing **$10,000** for 30 years at 7% annual return:

| Expense Ratio | Total | Fees over 30 years | You Lost |
|---------------|-------|-------------------|----------|
| 0.03% (VOO) | **$75,500** | ~$700 | — |
| 0.18% (QQQ) | $72,400 | ~$3,700 | $3,100 |
| 0.50% (active fund) | $66,100 | ~$10,000 | $9,400 |
| 1.00% (expensive fund) | **$57,400** | ~$18,700 | **$18,100** |

```
Formula: FV = PV × (1 + r - ER)^n

Where:
├── PV = initial amount ($10,000)
├── r = return (7%)
├── ER = expense ratio
└── n = number of years (30)
```

> 📊 **Conclusion:** The difference between 0.03% and 1.00% fees = **$18,100** in losses per $10,000!
> On $100,000 that's **$181,000** — the cost of a nice car or a house down payment.

### 📈 Active vs Passive Funds: Statistics

According to [SPIVA (S&P Indices Versus Active)](https://www.spglobal.com/spdji/en/research-insights/spiva/) report:

| Period | % of active funds that underperformed S&P 500 |
|--------|-----------------------------------------------|
| 1 year | 79% |
| 5 years | 89% |
| 10 years | 86% |
| 15 years | **90%** |
| 20 years | **93%** |

> Large-cap funds, as of year-end 2025. The one-year share varies a lot: it was 65% in 2024.

```
Why this happens:
├── High fees (1-2% vs 0.03%)
├── Trading costs (frequent transactions)
├── Tax inefficiency
└── Difficulty consistently beating the market
```

> ℹ️ **Survivorship bias** is not a reason they lag; it is what hides the lag. Failed
> funds close and drop out of the rankings, so the average of the survivors looks
> better than reality. SPIVA counts the closed funds.

> 💡 **Practical takeaway:** By buying a simple index ETF for 0.03%, you would historically have beaten about 90% of active funds over 15 years.

### Comparing Similar ETFs

```
Example: S&P 500 ETFs

          VOO        SPY        IVV
Expense:  0.03%      0.09%      0.03%
AUM:      all >$1B (mega-funds, verify on etf.com)
Spread:   $0.01      $0.01      $0.01
Provider: Vanguard   SPDR       iShares

Recommendation:
├── Long-term investing: VOO or IVV
├── Options trading: SPY (best liquidity)
└── Difference is minimal, pick any
```

---

## Lesson 6.4: Model ETF Portfolios

### The Course's Default Portfolio (3 ETFs)

This is the classic Bogleheads three-fund portfolio. The stock share follows the
"110 minus age" rule (Lesson 6.6); the rest goes into bonds.

| Age | VTI (US stocks) | VXUS (international stocks) | BND (bonds) | Stocks / bonds |
|-----|-----------------|-----------------------------|-------------|----------------|
| **30** | 60% | 20% | 20% | 80 / 20 |
| **45** | 50% | 15% | 35% | 65 / 35 |
| **60** | 40% | 10% | 50% | 50 / 50 |

Between these ages, move gradually: about 1 percentage point a year from stocks to
bonds. Other pages of the course refer back to this table.

> ⚠️ **This is a deliberate bet on the US, not a neutral middle.** The US is about
> 60% of the world stock market and other countries about 40% (that is how VT is
> built). In the course portfolio the US is 75-80% of stocks. The usual
> arguments for a tilt: you spend in dollars, and large US companies already earn
> money all over the world. What can go wrong: US leadership is not guaranteed. Over 2000-2009
> the whole US market returned −3% with dividends, while international stocks
> returned +28%. Over 2010-2024 it was the other way round: +561% versus +101%.
>
> **Don't want to make this bet?** Keep the same bond share and hold all your stocks
> in VT: at age 30 that is 80% VT and 20% BND.

**What you would have lived through** (with dividends, rebalanced yearly):

| Portfolio | 2007-2009 drop | Back to its previous high | 2022 |
|-----------|----------------|---------------------------|------|
| Age 30: 60/20/20 | −46% | February 2011 | −18% |
| Age 45: 50/15/35 | −38% | November 2010 | −17% |
| Age 60: 40/10/50 | −29% | March 2010 | −16% |

> ℹ️ Our calculation from daily prices of older share classes of the same Vanguard
> funds (VTSMX, VGTSX, VBMFX), before taxes and without new contributions. Past drops are not a
> limit on future ones.

### Even Simpler (2 ETFs)

```
"Lazy Portfolio" for age 30:
├── VTI (US Stocks): 80%
└── BND (US Bonds): 20%

Pro: one fund fewer
Con: an even bigger bet on the US — no international stocks at all
```

> 💡 **The simplest option is a single fund: a target-date index fund.** A
> target-date fund (e.g. Vanguard Target Retirement, Fidelity Freedom Index, Schwab
> Target Index) holds a globally diversified mix of stocks and bonds and
> **automatically grows more conservative as you age** (a glide path) — you never
> pick weights or rebalance. The mechanics of target-date funds are covered in
> [Module 3](/investing-course/en/module-03-instruments/). It's the ideal
> "set-and-forget" choice, especially **inside a 401(k)**. One caveat: in a
> **taxable** account target-date funds are tax-inefficient (internal rebalancing
> and the bond sleeve generate distributions) — there, separate ETFs are better.
> Choose an index-based fund, not an actively managed one.

### Four-Fund Portfolio

```
Splitting the bonds of the course portfolio (age 30) between the US and the world:
├── VTI (US Stocks): 60%
├── VXUS (International Stocks): 20%
├── BND (US Bonds): 10%
└── BNDX (International Bonds): 10%
```

> ℹ️ **Why BNDX?** International bonds are the largest asset class in the world, and
> BNDX diversifies the bond sleeve beyond the US (different economies and rate
> cycles). The key detail: BNDX is **USD-hedged**, so its job is to reduce risk, not
> to add currency swings (unhedged foreign bonds behave almost like a currency bet).
> It's not mandatory — the three-fund portfolio is complete without it — BNDX just
> broadens bond diversification a little for those who want it.

### All-Weather Portfolio (Ray Dalio)

```
For all economic conditions:
├── Long-term bonds: 40% (TLT)
├── US Stocks: 30% (VTI)
├── Intermediate bonds: 15% (IEF)
├── Gold: 7.5% (GLD)
└── Commodities: 7.5% (DBC)

Goal: stability in any conditions
Downside: may lag stocks in bull markets
```

> ⚠️ **40% in long-term bonds (TLT) is serious interest-rate risk.** TLT has a
> duration of ~16–17 years: in 2022, when rates jumped, it fell about 30% — like stocks
> in a crash. The portfolio's "all-weather" label doesn't change the fact that its
> single largest position is extremely sensitive to rising rates. If you use this
> model, understand what makes it "stable" and where its weak point is.

### 100% Stocks: A Deliberate Choice, Not the Default

```
No bonds, stocks at market-cap weight:
├── VTI (US Stocks): 60%
└── VXUS (International Stocks): 40%

⚠️ In 2007-2009 this portfolio lost 58%
   and only regained its previous high in February 2013.
Suitable if all of these are true:
├── horizon of 15+ years
├── stable income and a full emergency fund
└── you have lived through a 30%+ drop and sold nothing
```

> ⚠️ **"Aggressive" in the passive sense means more stocks and fewer bonds — not a bet
> on one sector or region.** Here "aggressive" = 100% stocks (no bonds), and the
> stocks themselves are held at market-cap weight (VTI + VXUS). Overweighting emerging
> markets (EM) beyond their market weight — which is only ~10% of global equities and
> ~25% of international — would be just as much an **uncompensated regional bet** as a
> sector tilt: VXUS already includes EM at market weight, so there's no need to add VWO
> separately. Adding VGT (technology) or any other sector/region fund is an optional,
> speculative tilt, not part of the core portfolio (the course warns against
> concentration — see QQQ / NASDAQ-100 in
> [ETF-ANALYSIS](/investing-course/en/ETF-ANALYSIS/)). If you do add such a tilt, keep
> it small (e.g. ≤10%) and understand that it's a bet.

### Dividend Portfolio

```
Focus on passive income:
├── SCHD (US Dividend): 40%
├── VYM (High Dividend): 30%
├── VIGI (International Dividend): 20%
└── VNQ (REITs): 10%

Expected yield: 3-4%
```

> ⚠️ **A dividend tilt isn't "better" than the broad market — and it's tax-inefficient.**
> What matters is total return (price appreciation + dividends), not dividend yield
> alone: $1 of dividend is $1 that's no longer in the share price. In a taxable account
> this portfolio forces you to pay tax on dividends every year even when you don't need
> the cash — and a taxable account is exactly where a yield-chaser is most likely to
> hold it. It's a deliberate choice for cash flow (e.g. in retirement), not a way to
> "beat" the index. REITs (VNQ) also pay ordinary (non-qualified) dividends — they
> belong in an IRA.

---

## Lesson 6.5: Portfolio Rebalancing

### Why Rebalancing is Needed

```
Example:
Initial allocation: 80/20 (stocks/bonds)

After two years (stocks up 50%, bonds up 2%):
├── Stocks: $100k × 0.80 × 1.50 = $120k → 85.5%
└── Bonds: $100k × 0.20 × 1.02 = $20.4k → 14.5%

New allocation: 85.5/14.5

Problem: risk is higher than planned!
Solution: sell stocks, buy bonds
```

### Rebalancing Methods

| Method | How It Works | Pros | Cons |
|--------|--------------|------|------|
| 📅 **Calendar-based** | Annually or quarterly | Simple, predictable | May miss large deviations |
| 📊 **Threshold (5%)** | When deviation >5% | Precise risk control | Requires monitoring |
| 🔄 **Hybrid** | Quarterly check + rebalance if >5% | Optimal balance | Harder to automate |
| 💰 **Via contributions** | New money to underweight | Tax-efficient | Requires regular deposits |

> ℹ️ **"5%" means percentage points, not percent.** This is **5 absolute
> percentage points**: at an 80/20 target you rebalance when stocks rise past 85%
> or fall below 75%. It is not "5% relative" (for a 20% holding that would be just 1
> point). The classic Bogleheads guideline is the **5/25 rule**: rebalance a
> holding when it has drifted either 5 percentage points OR 25% relative to its
> target — whichever comes first. For a large holding (stocks) the 5-point band
> usually triggers first; for a small one (say a 5% tilt) the "25% relative"
> band does — i.e. after a drift of only ~1.25 points.

### Tax Considerations

```
In taxable account:
├── Selling creates taxable event
├── Use tax-advantaged accounts for rebalancing
├── Direct new money to underweight
└── Combine with tax-loss harvesting

In IRA/401(k):
├── No tax consequences
└── Rebalance freely
```

---

## Lesson 6.6: Asset Allocation by Age

### "110 Minus Age" Rule

```
% stocks = 110 - Your age

Examples:
├── 25 years: 110 - 25 = 85% stocks
├── 40 years: 110 - 40 = 70% stocks
├── 55 years: 110 - 55 = 55% stocks
└── 70 years: 110 - 70 = 40% stocks

Remainder in bonds

⚠️ This is a simplified rule!
Consider your personal situation.
```

### Allocation Factors

| Factor | 🔼 More Stocks | 🔽 More Bonds |
|--------|----------------|---------------|
| **Horizon** | Long (20+ years) | Short (<10 years) |
| **Income** | Stable | Unstable |
| **Risk tolerance** | High | Low |
| **Retirement** | Secured (SS, pension) | Depends on portfolio |
| **Need capital soon?** | No | Yes (house, education) |

### Glide Path

```
Life cycle example:

Age 25: █████████████████░░░ 85% stocks
Age 35: ███████████████░░░░░ 75% stocks
Age 45: █████████████░░░░░░░ 65% stocks
Age 55: ███████████░░░░░░░░░ 55% stocks
Age 65: █████████░░░░░░░░░░░ 45% stocks
Age 75: ███████░░░░░░░░░░░░░ 35% stocks
```

---

## Practical Assignment

1. **Create your portfolio**:
   - Determine your age and risk tolerance
   - Choose stock/bond allocation
   - Select 2-4 ETFs to implement

2. **Compare ETFs**:
   - Find expense ratios for VTI, VOO, QQQ
   - Calculate fee difference over 30 years on $100,000

3. **Create a rebalancing plan**:
   - How often will you rebalance?
   - What deviation threshold will you set?

4. **Calculate**:
   - How many ETF shares can you buy with $5,000?
   - What will be the dividend yield?

---

## Additional Reading

| Resource | Description |
|----------|-------------|
| [ETF.com](https://www.etf.com/) | ETF analytics and screener |
| [Portfolio Visualizer](https://www.portfoliovisualizer.com/) | Portfolio backtesting and analysis |
| [Bogleheads: Three-Fund Portfolio](https://www.bogleheads.org/wiki/Three-fund_portfolio) | Classic three-fund portfolio |
| "The Bogleheads' Guide to Investing" — Larimore, Lindauer, LeBoeuf | Complete passive investing guide |

---

## Key Takeaways

- ETFs are the best instrument for most investors
- Expense ratio is critical for long-term returns
- 2-4 ETFs are enough for a complete portfolio
- Rebalancing maintains target risk level
- Asset allocation is the main return driver

---

## Self-Check Test

**Quick self-check (a few sample questions).** This scored widget is a short warm-up; the full self-check with answers is right below it, and a perfect score here doesn't replace it.

<div id="ic-quiz-root"></div>

<script type="application/json" id="ic-quiz-data">
{
  "questions": [
    {
      "q": "What ETFs make up the classic Bogleheads three-fund portfolio?",
      "options": ["VOO, QQQ, GLD", "VTI, VXUS, BND", "SPY, DIA, IWM", "ARKK, TSLA, NVDA"],
      "correct": 1,
      "explain": "The classic three-fund portfolio: VTI (US stocks), VXUS (international stocks), and BND (bonds)."
    },
    {
      "q": "What stock allocation does the «110 minus age» rule suggest for a 30-year-old investor?",
      "options": ["60%", "70%", "80%", "100%"],
      "correct": 2,
      "explain": "110 minus 30 equals 80% stocks (and 20% bonds)."
    },
    {
      "q": "When should you rebalance your portfolio?",
      "options": ["When deviation from target exceeds 5%, or roughly once a year", "Every trading day", "Only when the market drops 50%", "Never"],
      "correct": 0,
      "explain": "Rebalance when the deviation from your target allocation exceeds 5%, or roughly once a year."
    },
    {
      "q": "According to research, what explains ~90% of a portfolio's return variability over time?",
      "options": ["Selecting individual stocks", "Market timing", "Broker fee levels", "Asset allocation"],
      "correct": 3,
      "explain": "Asset allocation explains about 90% of the variability (variance) of portfolio returns over time."
    }
  ]
}
</script>

<details>
<summary markdown="span"><b>Question 1:</b> What is NAV and why might an ETF's price differ from it?</summary>

**Answer:** NAV (Net Asset Value) is the true value of the fund's assets. Market price can trade at a premium (above NAV) or discount (below NAV). For large ETFs, the difference is usually <0.05%.

</details>

<details>
<summary markdown="span"><b>Question 2:</b> What ETFs make up the classic Bogleheads three-fund portfolio?</summary>

**Answer:**
- VTI (US Stocks): 60%
- VXUS (International Stocks): 20%
- BND (Bonds): 20%

</details>

<details>
<summary markdown="span"><b>Question 3:</b> What rule helps determine stock allocation in a portfolio by age?</summary>

**Answer:** "110 minus age" = percentage in stocks. For example, at 30 years old: 110 - 30 = 80% stocks, 20% bonds.

</details>

<details>
<summary markdown="span"><b>Question 4:</b> When should you rebalance your portfolio?</summary>

**Answer:** When deviation from target allocation exceeds 5%, or once a year. Also when there are significant changes in life situation.

</details>

<details>
<summary markdown="span"><b>Question 5:</b> How does VOO differ from SPY?</summary>

**Answer:** Both track the S&P 500, but VOO has an expense ratio of 0.03% (vs 0.09% for SPY). SPY has better liquidity for options trading. For long-term investing, VOO is more cost-effective.

</details>

<details>
<summary markdown="span"><b>Question 6:</b> What determines ~90% of a portfolio's return variability over time according to research?</summary>

**Answer:** Asset Allocation explains ~90% of the **variability (variance) of portfolio returns** over time — NOT 90% of the return *level* (a common misreading). Market timing and stock selection explain the rest. See Module 7 (Lesson 7.3) for the detail and caveat.

</details>

**Results:**
- 5-6 correct: Excellent! Move on to Module 7
- 3-4 correct: Re-read sections on portfolios and rebalancing
- 0-2 correct: We recommend going through the module again

---

[← Module 5](/investing-course/en/module-05-strategies/) | [Module 7 →](/investing-course/en/module-07-risk-psychology/) · [📖 Glossary](/investing-course/en/GLOSSARY/)
