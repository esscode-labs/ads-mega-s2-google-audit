"""Lab 4: cost per conversion of every search campaign. Run from the playground root:
python labs/lab-04-gaql-micros-and-compatibility/cost_per_conv.py
"""

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from gaql_engine import run_file  # noqa: E402

# Columns: campaign.name, campaign.advertising_channel_type, metrics.cost_micros, metrics.conversions
result = run_file(ROOT / "queries" / "q04_filter_order_limit.gaql")

rows = []
for name, channel, cost_micros, conversions in result.rows:
    cost = cost_micros / 1_000_000
    if conversions:
        rows.append([name, round(cost, 2), conversions, round(cost / conversions, 2)])

out = Path(__file__).with_name("cost_per_conv.csv")
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["campaign", "cost", "conversions", "cost_per_conversion"])
    w.writerows(rows)
print(f"wrote {len(rows)} rows to {out}")
