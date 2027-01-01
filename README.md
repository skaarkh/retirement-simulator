# Australian Retirement Outcome Simulator

## Problem

**Question:** If an Australian super fund member spends a fixed amount each year in retirement, rising with inflation, what is the probability that their super runs out before they die?

**What "runs out" (ruin) means here:** the member's super balance reaches zero while they are still alive. From then on, they rely on the Age Pension alone.

### Why it matters

- **For members:** employers pay super on their workers' behalf, but most people don't know whether it will be enough. Knowing the risk of running out helps them decide whether to save more, retire later or spend less.
- **For super funds:** seeing the range of possible outcomes, not just the average, helps a fund design investment options and retirement products that suit its members.

### Base member

| Detail | Value |
|---|---|
| Age today | 39 |
| Salary before tax | $110,000 (placeholder) |
| Super balance | $90,000 (placeholder) |
| Retirement age | 65 |
| Relationship status | Single |
| Home | Owns their home |
| Retirement spending | To be set from the ASFA Retirement Standard |

The member retires two years before the Age Pension age of 67, so their super has to cover all of their spending in those years.

### Outputs

1. **Probability of ruin:** the share of simulations where super runs out before death
2. **Super balance at retirement,** in today's dollars
3. **Range of balances over time:** a fan chart showing good, typical and poor outcomes
4. **Yearly retirement income,** from super and the Age Pension combined, in today's dollars
5. **Probability of an income shortfall:** the share of simulations where total income, including the Age Pension, falls below the spending target in at least one year of retirement
