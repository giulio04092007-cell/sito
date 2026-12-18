---
title: Quant lab
publish: true
unlisted: true
description: "Case study: a Python lab that tests investment strategies in simulation, with pre-registration, a data vault and honest results."
---

[[laboratorio-quant|🇮🇹 Italiano]]

> [!warning] Simulation only
> No real money: backtests on historical data and simulated (paper) portfolios followed over time. Not investment advice.

*(Chart labels are in Italian: "Sviluppo" = development, "Cassaforte" = vault, "mercato" = market, "perdita massima" = maximum drawdown.)*

## The problem

Can an investment strategy built by a student with free data beat simply buying and holding the market, **after Italian costs and taxes**?

Finding a strategy that works on past data is easy. The hard part is telling whether it **really** works, or whether it's just luck and overfitting.

## The method

| Rule | What it is for |
|---|---|
| Pre-registration | rules and success threshold written and committed with Git **before** the test: no tweaking afterwards |
| Data vault | the most recent years of data stay locked and are opened **only once**, at the end |
| Deflated Sharpe ratio | when many variants are tried, it raises the bar to account for luck |
| Survivorship correction | uses the companies that actually existed at the time, not only those that survived until today |
| Italian costs and taxes | commissions, capital gains tax and stamp duty, as for a real retail investor |

## Results

### 1. A strategy that is perfect on the past can be a disaster

![Variant C10: +42.7% a year in development, maximum loss −80% in the vault](../immagini/cassaforte.svg)

Variant "C10" picked, each month, the best performer of the last 12 months among world stocks and gold, plus bitcoin from 2014 (when the euro data start). In development (2006-2017) it returned **+42.7% a year** and even passed the deflated Sharpe ratio. Once the vault was opened (2018-2026) it returned +14.9% a year against +10.2% for the market, but with a **maximum drawdown of −80%** from its peak: rejected, because the risk was far outside every threshold. Without the vault I would have approved it.

| | C10 development | Market development | C10 vault | Market vault |
|---|---|---|---|---|
| Annual return | **+42.7%** | +4.1% | +14.9% | +10.2% |
| Maximum drawdown | −36% | −53% | **−80%** | −34% |
| Sharpe | 1.10 | 0.46 | **0.58** | 0.92 |

The warning sign was there: from 2006 to 2015 C10 had tripled its capital; in 2016-17 alone, fully in bitcoin, it multiplied it by 31. The tests against luck were passed (deflated Sharpe 0.997 over 13 variants, probability of overfitting 3.6%), but they don't measure how much a result depends on a single asset. In the vault it returned more than the market, but with much higher risk: its Sharpe fell below the market's.

### 2. The "easy" edge was a data error

![How much using only surviving companies inflated the backtests, year by year](../immagini/sopravvissuti.svg)

The first model seemed to beat the market by **5.7% a year**. All of it was an error: it only used companies listed today, the survivors. Measured on the whole stock universe, the bias inflates results by **1.1 points a year** on average since 2010; a model that picks precisely the companies that did best amplifies it much more. Re-run with the companies that actually existed at the time, the model's edge disappeared completely, and the best strategy's edge fell to about **0.4 points**.

### 3. Almost every idea gets rejected

![Outcome of the 42 pre-registrations](../immagini/preregistrazioni.svg)

Of the 42 pre-registrations, 16 were performance tests: **13 rejected, 3 passed**: a new idea that improved a strategy by about 0.1 points, a balance-sheet filter added to the fundamental strategy, and a robustness test. The others were lab rules, measurements, or tests still running live.

## Data and limits

| | |
|---|---|
| **US stocks** | *historical* S&P 500: 1,209 tickers, including those that left the index. The first model used today's 134 companies, which is where the survivorship error came from |
| **Other assets** | world stocks, gold and bitcoin (euro data from 2014) |
| **Periods** | development 2006-2017, vault 2018-2026 |
| **Sources** | Yahoo Finance (prices), FRED (rates and macro), SEC (financial statements): all free |
| **Checks** | dozens of automated tests, including one that blocks any change to the fixed thresholds of the pre-registrations |

**What this project does not prove:**
- **Incomplete data**: Yahoo has prices for only 66% of the companies that were in the S&P 500 in 2010 (98% in 2025). So results on US stocks really count only from 2019, the first year with at least 85% coverage.
- **Europe**: the European stocks result uses 60 of today's companies, so it has the same survivorship error and I don't consider it valid.
- **No real money**: the best strategies are tracked live only in simulation, for a few weeks so far. A verdict needs 2-3 years.
- **Code written with AI**: most of the code was written by AI assistants. That is why every result has to pass the automated tests and the thresholds fixed beforehand in the pre-registration.

## What I learned

1. **Beating the market is genuinely hard**: Italian costs and taxes eat almost all the edge of active trading.
2. **Big edges are almost always errors**: survivorship, too many trials, data that "sees the future".
3. **The method exists to stop illusions**, not to find the winning strategy.
4. **The real verdict only comes live**: the best strategies are now followed in simulation, and it takes 2-3 years.

## Tools

**Python** (pandas, NumPy, SciPy, matplotlib) · free market data (Yahoo Finance, FRED, SEC) · **Git** for pre-registrations · AI assistants to write the code. The code is in a private repository for now.
