"""Expected results computed from the CSVs with plain Python (independent of the GAQL engine)."""

from .lib import data, money


def search_campaigns():
    return [
        c
        for c in data("campaigns.csv")
        if c["campaign.advertising_channel_type"] == "SEARCH" and c["campaign.status"] == "ENABLED"
    ]


def cost_per_conversion():
    return {
        c["campaign.name"]: money(c["metrics.cost_micros"]) / int(c["metrics.conversions"]) for c in search_campaigns()
    }


def waste_terms(min_cost=40, min_clicks=0, use_180=False):
    out = []
    for t in data("search_terms.csv"):
        conv = int(t["conversions_180d"] if use_180 else t["metrics.conversions"])
        if (
            money(t["metrics.cost_micros"]) >= min_cost
            and int(t["metrics.conversions"]) == 0
            and conv == 0
            and int(t["metrics.clicks"]) >= min_clicks
        ):
            out.append((t["search_term_view.search_term"], money(t["metrics.cost_micros"])))
    return out


def terms_by_cost():
    rows = sorted(data("search_terms.csv"), key=lambda t: -int(t["metrics.cost_micros"]))
    return [money(t["metrics.cost_micros"]) for t in rows]


FIVE_TERMS = [
    "free tea samples",
    "tea kettle repair",
    "how to cancel tea subscription",
    "tea plant care pdf",
    "tea mug amazon",
]
