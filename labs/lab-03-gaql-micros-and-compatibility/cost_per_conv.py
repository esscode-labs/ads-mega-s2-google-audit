"""Lab 4: cost per conversion of every search campaign. Run from the playground root:
python labs/lab-04-gaql-micros-and-compatibility/cost_per_conv.py
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from gaql_engine import run_file  # noqa: E402

# Columns: campaign.name, campaign.advertising_channel_type, metrics.cost_micros, metrics.conversions
result = run_file(ROOT / "queries" / "q04_filter_order_limit.gaql")

rows = []
for name, channel, cost_micros, conversions in result.rows:
    # TODO 1: convert micros to dollars (divide by 1,000,000)
    # TODO 2: cost per conversion = cost / conversions (skip a campaign with 0 conversions)
    # TODO 3: append [name, cost, conversions, cost_per_conversion] to rows
    pass

# TODO 4: write the rows to cost_per_conv.csv next to this script, header: campaign,cost,conversions,cost_per_conversion
