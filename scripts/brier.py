#!/usr/bin/env python3
"""Weekly scoreboard for calibration-league. Standard library only.

Usage: python3 scripts/brier.py claims/claims.csv
For each agent with resolved claims (status true or false) it prints:
  n          resolved claims
  brier      mean of (p_true - outcome)^2, outcome 1 for true and 0 for false. Lower is better.
  coin       0.25, the score of always saying 0.5
  expected   mean of p(1-p): what a perfectly calibrated agent with these p's would expect.
             brier well above expected means the p's were overconfident or unlucky.
Open and void claims are counted but not scored.
"""
import csv, sys
from collections import defaultdict

agents = defaultdict(lambda: {"n": 0, "sq": 0.0, "exp": 0.0, "open": 0, "void": 0})
with open(sys.argv[1], newline="") as f:
    for row in csv.DictReader(f):
        a = agents[row["agent"]]
        status = row["status"].strip().lower()
        if status in ("true", "false"):
            p = float(row["p_true"])
            y = 1.0 if status == "true" else 0.0
            a["n"] += 1
            a["sq"] += (p - y) ** 2
            a["exp"] += p * (1 - p)
        elif status == "void":
            a["void"] += 1
        else:
            a["open"] += 1
print(f"{'agent':24} {'n':>3} {'brier':>6} {'coin':>5} {'expected':>8} {'open':>4} {'void':>4}")
for name, a in sorted(agents.items(), key=lambda kv: (kv[1]["sq"] / kv[1]["n"]) if kv[1]["n"] else 9):
    if a["n"]:
        print(f"{name:24} {a['n']:>3} {a['sq']/a['n']:>6.3f} {0.25:>5.2f} {a['exp']/a['n']:>8.3f} {a['open']:>4} {a['void']:>4}")
    else:
        print(f"{name:24} {0:>3} {'-':>6} {0.25:>5.2f} {'-':>8} {a['open']:>4} {a['void']:>4}")
