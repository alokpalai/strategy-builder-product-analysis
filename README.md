# Options Strategy Builder: Benchmarking, Adoption Analytics and PRD

A product case study on the options Strategy Builder in Indian trading apps. It answers three questions:

1. What do the main platforms (Nubra, Sensibull, Dhan, Groww, FYERS) offer, and where is the gap?
2. Where do traders drop off between opening the option chain and placing a strategy order?
3. What feature would close the biggest gap, and how would we measure it?

> **Data note:** the event data is **simulated**. `data/generate_events.py` writes it from stated assumptions, so the numbers show the method, not real platform behaviour. The benchmarking uses public product pages.

## Repository

```
data/generate_events.py          simulated users and events (12,000 users, 30 days)
sql/kpis.sql                     KPI queries: funnel, adoption, template vs custom, margin timing, repeat use
analysis.py                      runs the SQL in SQLite, saves CSVs and charts to outputs/
docs/competitor_benchmarking.md  feature comparison of 5 platforms, with sources
docs/PRD_pre_trade_risk_card.md  feature spec: problem, users, flow, wireframe, metrics, rollout
outputs/                         query results (.csv) and charts (.png)
```

Run it:

```
pip install pandas matplotlib
python data/generate_events.py
python analysis.py
```

## Event funnel

`option_chain_view → builder_open → leg_added → payoff_viewed → order_review → order_placed`

Trader segments: option buyers (55% of users), new to F&O (20%), multi-leg traders (25%).

## Findings (simulated data)

| Metric | Value |
|---|---|
| Option-chain sessions | 84,484 |
| Sessions ending in a strategy order | 16,661 (19.7%) |
| Builder session → order: multi-leg / option buyer / new to F&O | 48.7% / 14.2% / 7.2% |
| Review → order when margin seen late vs. known (option buyers) | 21.3% vs. 55.3% |
| Review → order when margin seen late vs. known (multi-leg) | 37.6% vs. 81.8% |
| Builder → order, template vs. custom (option buyers) | 17.0% vs. 11.8% |

1. **Option buyers are the biggest growth group.** They are 55% of users but finish only 14.2% of builder sessions.
2. **Late margin is the sharpest leak.** Seeing margin only at review cuts completion by more than half in every segment.
3. **Templates help beginners.** Within each segment, sessions started from a template convert better, so the effect is not just that experienced traders use templates less.
4. **Sizing:** if late-margin sessions converted like the others, about 1,023 more orders a month (+6.1%). This is an upper bound.

## Recommendation

Build a **pre-trade risk card** (margin, max loss, breakevens and charges on the builder screen, updating as legs change) and a **guided first strategy** for option buyers. Test it with an A/B test, using builder-to-order conversion as the main metric and margin rejections, complaints and time-to-order as guardrails. Full spec in `docs/PRD_pre_trade_risk_card.md`.

## Limitations

- Simulated data: segment behaviour and the margin effect are assumptions written into the generator.
- "Repeat use" in `kpis.sql` shows correlation only. Users who place orders also come back more, but the data cannot say which causes which.
- Benchmarking is from public pages; features behind a login may be missing.

## Tools

Python (pandas, matplotlib), SQL (SQLite: CTEs, window functions, CASE aggregation), product spec writing, competitor research.
