"""
Generate a SIMULATED event log for an options Strategy Builder feature.

No real user data is used. The behaviour assumptions below are written
down openly so anyone reading the project can see how the data was made.

Funnel per session (each step is an event):
  option_chain_view -> builder_open -> leg_added (>=2 legs) -> payoff_viewed
  -> order_review -> order_placed

Output: data/users.csv, data/events.csv
"""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

SEED = 42
N_USERS = 12000
DAYS = 30
START = datetime(2026, 10, 1, 9, 15)

random.seed(SEED)
OUT = Path(__file__).resolve().parent

# Trader segments (share of users)
SEGMENTS = {
    "option_buyer": 0.55,      # mostly buys single calls/puts
    "new_to_fo": 0.20,         # recently activated F&O
    "multileg_trader": 0.25,   # already trades spreads / straddles
}

# Probability of moving to the next funnel step, by segment.
# Keys are the step being reached.
STEP_P = {
    "option_buyer":    {"builder_open": 0.18, "leg_added": 0.62, "payoff_viewed": 0.80, "order_review": 0.55, "order_placed": 0.55},
    "new_to_fo":       {"builder_open": 0.22, "leg_added": 0.55, "payoff_viewed": 0.78, "order_review": 0.45, "order_placed": 0.42},
    "multileg_trader": {"builder_open": 0.60, "leg_added": 0.85, "payoff_viewed": 0.85, "order_review": 0.80, "order_placed": 0.82},
}
# Starting from a ready-made template lifts leg_added and order_review
TEMPLATE_SHARE = {"option_buyer": 0.45, "new_to_fo": 0.55, "multileg_trader": 0.25}
TEMPLATE_LIFT = {"leg_added": 1.25, "order_review": 1.15}
# Seeing the required margin only at order review causes extra drop for
# smaller accounts (margin shock). Applied at the order_placed step.
MARGIN_SHOCK_P = {"option_buyer": 0.35, "new_to_fo": 0.40, "multileg_trader": 0.08}
MARGIN_SHOCK_DROP = 0.55   # share of shocked sessions that abandon

PLATFORMS = {"app": 0.7, "web": 0.3}
SESSIONS_PER_USER = {"option_buyer": (2, 10), "new_to_fo": (1, 6), "multileg_trader": (6, 18)}
STEPS = ["option_chain_view", "builder_open", "leg_added", "payoff_viewed", "order_review", "order_placed"]


def pick(d):
    r, acc = random.random(), 0.0
    for k, w in d.items():
        acc += w
        if r <= acc:
            return k
    return k


def main():
    users, events = [], []
    eid = 0
    for uid in range(1, N_USERS + 1):
        seg = pick(SEGMENTS)
        platform = pick(PLATFORMS)
        signup_day = random.randint(0, DAYS - 1)
        users.append({"user_id": uid, "segment": seg, "platform": platform,
                      "first_seen": (START + timedelta(days=signup_day)).date().isoformat()})
        lo, hi = SESSIONS_PER_USER[seg]
        n_sessions = random.randint(lo, hi)
        # users who placed a strategy order once come back to the builder more often
        placed_before = False
        for s in range(n_sessions):
            day = random.randint(signup_day, DAYS - 1)
            t = START + timedelta(days=day, minutes=random.randint(0, 375))
            sid = f"{uid}-{s}"
            used_template = random.random() < TEMPLATE_SHARE[seg]
            margin_shock = random.random() < MARGIN_SHOCK_P[seg]
            for step in STEPS:
                if step != "option_chain_view":
                    p = STEP_P[seg][step]
                    if step == "builder_open" and placed_before:
                        p = min(0.95, p * 1.8)
                    if used_template and step in TEMPLATE_LIFT:
                        p = min(0.97, p * TEMPLATE_LIFT[step])
                    if step == "order_placed" and margin_shock:
                        p = p * (1 - MARGIN_SHOCK_DROP)
                    if random.random() > p:
                        break
                eid += 1
                t += timedelta(seconds=random.randint(5, 90))
                events.append({
                    "event_id": eid, "user_id": uid, "session_id": sid,
                    "event_name": step, "event_time": t.isoformat(sep=" "),
                    "used_template": int(used_template if step != "option_chain_view" else 0),
                    "margin_shown_late": int(margin_shock),
                })
                if step == "order_placed":
                    placed_before = True

    with open(OUT / "users.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=users[0].keys()); w.writeheader(); w.writerows(users)
    with open(OUT / "events.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=events[0].keys()); w.writeheader(); w.writerows(events)
    print(f"users: {len(users):,}  events: {len(events):,}")


if __name__ == "__main__":
    main()
