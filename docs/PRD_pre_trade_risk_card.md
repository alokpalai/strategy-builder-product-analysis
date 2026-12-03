# PRD: Pre-Trade Risk Card and Guided First Strategy

**Product:** Options Strategy Builder
**Author:** Alok
**Status:** Proposal (portfolio project, based on simulated data)

## 1. Problem

Traders build a strategy and look at the payoff, but many leave before placing the order. In the simulated data:

- Only 19.7% of option-chain sessions end in a strategy order.
- When the required margin is first seen only on the order review screen, review-to-order conversion falls sharply: 81.8% to 37.6% for multi-leg traders and 55.3% to 21.3% for option buyers.
- Option buyers and traders new to F&O rarely finish: 14.2% and 7.2% of their builder sessions end in an order, against 48.7% for multi-leg traders.

## 2. Users

| Segment | What they want | Main pain point |
|---|---|---|
| Option buyer | Cheaper or safer version of a directional bet (e.g. a spread instead of a naked call) | Does not know which strikes to pick; surprised by margin when selling a leg |
| New to F&O | Understand the risk before the first trade | Too many numbers, no clear "how much can I lose" |
| Multi-leg trader | Fast entry with good fills | Margin and charges shown late; has to recheck on another screen |

## 3. Goals and non-goals

**Goals**
- Show margin, max loss, max profit, breakevens and charges on the builder screen, before the trader taps "Review".
- Give option buyers a guided path to their first spread.

**Non-goals**
- Recommending trades or strategies (not investment advice).
- Changing order execution logic.

## 4. Proposed solution

**A. Pre-trade risk card** (sticky at the bottom of the builder, updates as legs change)
- Required margin vs. available funds, with a clear warning if funds are short
- Max profit, max loss, breakevens
- Estimated charges (brokerage, STT, exchange fees)
- One line in plain language: "You can lose up to ₹X if NIFTY closes above Y on expiry."

**B. Guided first strategy** (shown to users with no previous strategy order)
- Ask the trader's view: bullish, bearish, range-bound
- Suggest 2–3 templates for that view, with strikes pre-filled near the money
- Show the risk card before they can review the order

## 5. User flow

1. Option chain → tap "Build strategy"
2. First-time user: pick a view → pick a template. Returning user: add legs directly
3. Builder shows payoff and the risk card; card updates on every leg change
4. If funds are short: card shows the gap and an "Add funds" link
5. Review → Place order as one basket

## 6. Wireframe (text)

```
+------------------------------------------+
| NIFTY 26 Dec   Bull Call Spread          |
|  BUY 24000 CE  x1   SELL 24200 CE  x1    |
|  [ payoff chart ]                        |
+------------------------------------------+
| Margin needed  ₹--,---  | Available ₹--  |
| Max profit ₹-,--- | Max loss ₹-,---      |
| Breakeven 24,0xx  | Charges ~₹--         |
| You can lose up to ₹-,--- at expiry.     |
|              [ Review order ]            |
+------------------------------------------+
```

## 7. Success metrics

| Type | Metric | Target (to validate) |
|---|---|---|
| Primary | Builder session → order placed | +3 to +5 pts |
| Secondary | Review → order placed | Close half the gap between "margin known" and "margin seen late" |
| Secondary | % option buyers placing a first strategy order within 30 days | +2 pts |
| Guardrail | Orders rejected for insufficient margin | Should fall |
| Guardrail | Strategy P&L complaints / support tickets on "unexpected loss" | Must not rise |
| Guardrail | Time from builder open to order (multi-leg traders) | Must not rise more than 5% |

## 8. Sizing

If sessions that saw margin late converted like sessions where margin was known up front, the simulated data gives about 1,023 more strategy orders a month, a 6.1% increase on 16,661. This is an upper bound: it assumes the card removes the whole effect.

## 9. Rollout and experiment

- A/B test: 50% of builder users get the risk card for 2 weeks
- Split results by segment and by app vs. web
- Guided first strategy as a separate test, only for users with no previous strategy order

## 10. Open questions

- Can margin be computed fast enough to update on every leg change (exchange SPAN + exposure)?
- How do we show charges accurately when the order may fill in parts?
- Should the card also show expected slippage, using Nubra's execution data?
