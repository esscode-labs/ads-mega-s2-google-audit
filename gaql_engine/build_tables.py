#!/usr/bin/env python3
"""Build the engine-only tables in gaql_engine/tables/ from the course CSVs in data/.

The course CSVs are one 30-day snapshot. Some course queries need a finer grain (per day, per hour,
per day of week, per country) or resources that have no CSV (ad groups, negatives, campaign assets).
This script derives those tables so that EVERY number adds up to the course CSVs.
Deterministic (fixed seed): running it twice writes identical files.

Usage:  python -m gaql_engine.build_tables
"""

import csv
import datetime as dt
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
OUT = Path(__file__).resolve().parent / "tables"
SEED = 20261227
END = dt.date(2026, 12, 24)  # LAST_30_DAYS ends yesterday; the playground "today" is 2026-12-25
DAYS = 30
DOW = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]


def read(name):
    with open(DATA / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def write(name, header, rows):
    OUT.mkdir(exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def allocate(total, weights):
    """Split an integer total by weights (largest remainder): the parts always add up to total."""
    s = sum(weights)
    if total == 0 or s == 0:
        return [0] * len(weights)
    raw = [total * w / s for w in weights]
    parts = [int(r) for r in raw]
    left = total - sum(parts)
    order = sorted(range(len(weights)), key=lambda i: (raw[i] - parts[i], -i), reverse=True)
    for i in order[:left]:
        parts[i] += 1
    return parts


def main():
    rng = random.Random(SEED)
    campaigns = [c for c in read("campaigns.csv")]
    cid = {c["campaign.name"]: c["campaign.id"] for c in campaigns}
    METRICS = ["metrics.impressions", "metrics.clicks", "metrics.cost_micros", "metrics.conversions"]
    active = [c for c in campaigns if int(c["metrics.clicks"]) > 0]

    # ---- daily: campaign x date
    dates = [END - dt.timedelta(days=DAYS - 1 - i) for i in range(DAYS)]
    rows = []
    for c in active:
        w = [rng.uniform(0.6, 1.4) * (0.8 if d.weekday() >= 5 else 1.0) for d in dates]
        cw = [x * rng.uniform(0.7, 1.3) for x in w]
        cols = [allocate(int(c[m]), cw if m == "metrics.conversions" else w) for m in METRICS]
        for i, d in enumerate(dates):
            rows.append([c["campaign.name"], d.isoformat()] + [cols[j][i] for j in range(4)] + [cols[3][i]])
    write("daily.csv", ["campaign.name", "segments.date"] + METRICS + ["metrics.all_conversions"], rows)

    # ---- day of week: campaign x weekday
    dow_w = [1.0, 1.05, 1.1, 1.05, 0.95, 0.8, 0.7]
    rows = []
    for c in active:
        cols = [allocate(int(c[m]), dow_w) for m in METRICS]
        for i, name in enumerate(DOW):
            rows.append([c["campaign.name"], name] + [cols[j][i] for j in range(4)])
    write("day_of_week.csv", ["campaign.name", "segments.day_of_week"] + METRICS, rows)

    # ---- hour of day (account time zone): campaign x hour; no conversions in the small hours
    hour_w = [
        0.3,
        0.2,
        0.2,
        0.2,
        0.3,
        0.6,
        1.0,
        1.4,
        1.7,
        1.8,
        1.8,
        1.7,
        1.6,
        1.6,
        1.6,
        1.5,
        1.5,
        1.6,
        1.7,
        1.6,
        1.3,
        1.0,
        0.7,
        0.5,
    ]
    conv_w = [0 if h < 5 else w for h, w in enumerate(hour_w)]
    rows = []
    for c in active:
        cols = [allocate(int(c[m]), conv_w if m == "metrics.conversions" else hour_w) for m in METRICS]
        for h in range(24):
            rows.append([c["campaign.name"], h] + [cols[j][h] for j in range(4)])
    write("hours.csv", ["campaign.name", "segments.hour"] + METRICS, rows)

    # ---- geography: country level; totals equal the sum of all campaigns
    tot = {m: sum(int(c[m]) for c in campaigns) for m in METRICS}
    share = [
        ("2840", "PRESENCE", 0.955),
        ("2124", "PRESENCE", 0.02),
        ("2826", "AREA_OF_INTEREST", 0.011),
        ("2356", "AREA_OF_INTEREST", 0.014),
    ]
    sw = [s for _, _, s in share]
    cols = {m: allocate(tot[m], sw) for m in METRICS}
    conv = [tot["metrics.conversions"] - 1, 1, 0, 0]
    rows = [
        [cn, lt, cols["metrics.clicks"][i], cols["metrics.cost_micros"][i], conv[i]]
        for i, (cn, lt, _) in enumerate(share)
    ]
    write(
        "geo.csv",
        [
            "geographic_view.country_criterion_id",
            "geographic_view.location_type",
            "metrics.clicks",
            "metrics.cost_micros",
            "metrics.conversions",
        ],
        rows,
    )

    # ---- ad groups: metrics from search_terms.csv; one empty ad group in the paused campaign, one removed
    agg = {}
    for t in read("search_terms.csv"):
        k = (t["campaign.name"], t["ad_group.name"])
        a = agg.setdefault(k, [0, 0, 0, 0])
        for i, m in enumerate(["metrics.impressions", "metrics.clicks", "metrics.cost_micros", "metrics.conversions"]):
            a[i] += int(t[m])
    groups = sorted(agg) + [("Search - Winter Promo", "Winter Offer"), ("Search - Generic Broad", "Old Test")]
    status = {("Search - Generic Broad", "Old Test"): "REMOVED"}
    rows, gid = [], 5001
    for k in groups:
        rows.append([cid[k[0]], k[0], gid, k[1], status.get(k, "ENABLED")] + agg.get(k, [0, 0, 0, 0]))
        gid += 1
    write(
        "ad_groups.csv",
        ["campaign.id", "campaign.name", "ad_group.id", "ad_group.name", "ad_group.status"] + METRICS,
        rows,
    )

    # ---- ad metrics: ad group metrics split between its ads; a disapproved ad does not serve
    gm = {(r[1], r[3]): r[5:] for r in rows}
    ads = read("ads.csv")
    weight = {"9001": 0.6, "9002": 0.4, "9004": 0.7, "9005": 0.3, "9006": 0.0}
    by_group = {}
    for a in ads:
        by_group.setdefault((a["campaign.name"], a["ad_group.name"]), []).append(a["ad_group_ad.ad.id"])
    metric = {}
    for k, ids in by_group.items():
        ws = [weight.get(i, 1.0) for i in ids]
        cols = [allocate(gm[k][j], ws) for j in range(4)]
        for n, i in enumerate(ids):
            metric[i] = [cols[j][n] for j in range(4)]
    rows = [[a["ad_group_ad.ad.id"], "RESPONSIVE_SEARCH_AD", "REVIEWED"] + metric[a["ad_group_ad.ad.id"]] for a in ads]
    write(
        "ads_extra.csv",
        ["ad_group_ad.ad.id", "ad_group_ad.ad.type", "ad_group_ad.policy_summary.review_status"] + METRICS,
        rows,
    )

    # ---- negatives: existing campaign-level negative keywords (campaign_criterion)
    neg = [
        ("112", "jobs", "PHRASE", "ENABLED"),
        ("114", "jobs", "PHRASE", "ENABLED"),
        ("114", "careers", "PHRASE", "ENABLED"),
        ("114", "tea tracker", "EXACT", "REMOVED"),
        ("113", "teapot", "EXACT", "ENABLED"),
        ("113", "free", "BROAD", "ENABLED"),
        ("116", "winter", "PHRASE", "ENABLED"),
    ]
    write(
        "negatives.csv",
        [
            "campaign.id",
            "campaign_criterion.keyword.text",
            "campaign_criterion.keyword.match_type",
            "campaign_criterion.negative",
            "campaign_criterion.status",
        ],
        [[a, b, c, True, d] for a, b, c, d in neg],
    )

    # ---- campaign conversion value (default value 1.0 per conversion) and conversion action settings
    write(
        "campaign_values.csv",
        ["campaign.id", "metrics.conversions_value"],
        [[c["campaign.id"], float(c["metrics.conversions"])] for c in campaigns],
    )
    lookback = {"7001": 30, "7002": 30, "7003": 30, "7004": 30, "7005": 30, "7006": 30}
    model = {"7002": "GOOGLE_ADS_LAST_CLICK", "7005": "GOOGLE_ADS_LAST_CLICK"}
    write(
        "conversion_action_settings.csv",
        [
            "conversion_action.id",
            "conversion_action.attribution_model_settings.attribution_model",
            "conversion_action.click_through_lookback_window_days",
        ],
        [
            [
                a["conversion_action.id"],
                model.get(a["conversion_action.id"], "GOOGLE_SEARCH_ATTRIBUTION_DATA_DRIVEN"),
                lookback[a["conversion_action.id"]],
            ]
            for a in read("conversion_actions.csv")
        ],
    )

    # ---- campaign assets: sitelinks, callouts and snippets (some campaigns miss extras)
    plan = {
        "111": ["SITELINK", "SITELINK", "SITELINK", "CALLOUT", "CALLOUT", "STRUCTURED_SNIPPET"],
        "112": ["SITELINK", "SITELINK", "CALLOUT"],
        "113": ["SITELINK"],
        "114": ["CALLOUT", "CALLOUT"],
        "116": ["SITELINK"],
    }
    rows, aid = [], 880001
    for camp, types in plan.items():
        for t in types:
            rows.append([camp, f"customers/1234567890/assets/{aid}", t, "ENABLED"])
            aid += 1
    write(
        "campaign_assets.csv",
        ["campaign.id", "campaign_asset.asset", "campaign_asset.field_type", "campaign_asset.status"],
        rows,
    )


if __name__ == "__main__":
    main()
