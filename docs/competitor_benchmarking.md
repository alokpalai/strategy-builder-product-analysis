# Competitor Benchmarking: Options Strategy Builders in India

Desk research done in December 2026 from each company's public product pages and support articles (links at the end). "Not found" means I could not confirm it from public pages, not that the feature is missing. Check each row on the live apps before relying on it.

## Feature comparison

| Capability | Nubra | Sensibull (Zerodha) | Dhan Options Trader | Groww | FYERS |
|---|---|---|---|---|---|
| Custom multi-leg builder | Yes (multi-leg strategy builder) | Yes | Yes | Yes, from option chain basket | Yes |
| Ready-made templates | Not found | Yes, 20+ | Yes, 14 quick-create + pre-built | Not found | Yes, pre-built |
| Payoff chart | Not found on public pages | Yes, plus payoff table | Yes, real-time | Yes, plus "Advance Payoff" what-if by date | Yes |
| Greeks at strategy level | Not found | Yes | Yes | Yes (Greeks on option chain) | Yes |
| Margin shown before order | Not found | Yes (margin estimates) | Yes, instant margin | Not found | Yes, margin and charges |
| Probability of profit (POP) | Not found | Not found | Yes | Yes | Not found |
| One-click basket execution | Yes, all legs submitted as one strategy | Yes, on supported brokers | Yes, basket | Yes, basket mode | Yes |
| Exit rules on combined position | Smart Flexi Orders (check exact scope) | Not found | Not found | Safe Exit, OCO, trailing SL (position level) | Yes, TradeFlow: SL and P&L exits |
| Save / compare strategies | Not found | Draft portfolios | Save; compare up to 6 on charts | Position grouping | Saved setups |
| Paper trading | Not found | Yes | Not found | Not found | Yes |
| API access | Yes | Not found | Not found | Not found | Yes |
| Tick-level option chain | Yes | Not found | Not found | Not found | Not found |

## What I take from this

1. **Building and viewing the payoff is now table stakes.** Every major platform has a multi-leg builder, a payoff view and basket execution. Competing on these alone will not win traders.
2. **The gap is between "payoff looks good" and "order placed".** Platforms show margin, charges and max loss in different places and at different moments. If a trader only learns the margin at the last screen, they drop off. This is what the analysis in this repo looks at.
3. **Nubra's edge is execution.** Its public positioning (smart orders, tick-level data, API, one-strategy submission) is about execution quality. A user on a trading community reported that their slippage dropped after moving multi-leg trades to Nubra. Making that edge visible inside the builder (expected slippage, fill handling) is a differentiation opportunity.
4. **Beginners need a guided path.** Sensibull and Dhan lean on templates and wizards. Option buyers moving to their first spread are the largest group to grow.

## Sources

- Nubra: company description in the Nubra Product Intern JD (Dec 2026); user reports summarised at multibagg.ai ("OptionX vs Nubra: Multi-leg Options Execution India")
- Sensibull: sensibull.com feature list; blog.sensibull.com (Payoff Table); zerodha.com/z-connect posts on Strategy Builder; equitiesindia.com Sensibull review (margin estimates)
- Dhan: dhan.co/options-trader-web/option-strategy-builder; dhan.co/support (Strategy Builder, POP, save strategy); community.dhan.co launch post
- Groww: groww.in/blog/option-chain-for-advanced-trading-on-groww; groww.in/updates/advance-payoff-options-strategy; groww.in/blog/trade-with-control-on-groww; groww.in/blog/option-selling-on-groww-app
- FYERS: support.fyers.in "What is Strategy Builder in FYERS?"; fyers.in/products/tradeflow; fyers.in notice board (Strategy builder is now live)
