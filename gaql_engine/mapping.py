"""Which CSV answers which GAQL resource. See MAPPING.md for the human-readable version."""

from dataclasses import dataclass, field

# folder: "data" = the course CSVs, "tables" = tables derived by build_tables.py
CUSTOMER_ALIASES = {
    "customer_id": "customer.id",
    "descriptive_name": "customer.descriptive_name",
    "currency_code": "customer.currency_code",
    "time_zone": "customer.time_zone",
}


@dataclass
class Table:
    csv: str
    folder: str = "data"
    aliases: dict = field(default_factory=dict)  # csv column -> GAQL field
    defaults: dict = field(default_factory=dict)  # GAQL field -> constant (the CSV has no such column)
    merge: tuple = None  # (csv, folder, key field): left join extra columns by key
    ignore: tuple = ()  # WHERE fields this table cannot apply (account-level data)
    long_window: dict = field(default_factory=dict)  # field -> csv column used for windows over 60 days
    note: str = ""


RESOURCES = {
    "customer": [Table("account_info.csv", aliases=CUSTOMER_ALIASES)],
    "campaign": [
        Table("campaigns.csv", merge=("campaign_values.csv", "tables", "campaign.id")),
        Table("daily.csv", "tables"),
        Table("day_of_week.csv", "tables"),
        Table("hours.csv", "tables"),
        Table("devices.csv"),
        Table(
            "conversion_actions.csv",
            aliases={"conversion_action.name": "segments.conversion_action_name"},
            ignore=("campaign.status",),
            note="conversion counts are account-wide in this playground: the campaign filter is not applied",
        ),
    ],
    "ad_group": [Table("ad_groups.csv", "tables")],
    "ad_group_ad": [Table("ads.csv", merge=("ads_extra.csv", "tables", "ad_group_ad.ad.id"))],
    "keyword_view": [
        Table(
            "keywords.csv",
            defaults={"ad_group_criterion.status": "ENABLED"},
            long_window={"metrics.conversions": "conversions_180d"},
        )
    ],
    "search_term_view": [Table("search_terms.csv", long_window={"metrics.conversions": "conversions_180d"})],
    "campaign_criterion": [Table("negatives.csv", "tables")],
    "campaign_asset": [Table("campaign_assets.csv", "tables")],
    "geographic_view": [Table("geo.csv", "tables")],
    "conversion_action": [
        Table("conversion_actions.csv", merge=("conversion_action_settings.csv", "tables", "conversion_action.id"))
    ],
}

# Which parent attribute groups each resource may take from a dimension CSV.
PARENTS = {
    "customer": [],
    "geographic_view": [],
    "conversion_action": [],
    "campaign": ["campaign", "campaign_budget"],
    "campaign_criterion": ["campaign", "campaign_budget"],
    "campaign_asset": ["campaign", "campaign_budget"],
    "ad_group": ["campaign", "campaign_budget", "ad_group"],
    "ad_group_ad": ["campaign", "campaign_budget", "ad_group"],
    "keyword_view": ["campaign", "campaign_budget", "ad_group"],
    "search_term_view": ["campaign", "campaign_budget", "ad_group"],
}

# Parent attributes joined from a dimension CSV (the API returns them with the child resource).
DIMENSIONS = {
    "campaign": ("campaigns.csv", ("campaign.id", "campaign.name")),
    "campaign_budget": ("campaigns.csv", ("campaign.id", "campaign.name")),
    "ad_group": ("ad_groups.csv", ("ad_group.id", "campaign.name+ad_group.name")),
}
DIM_FOLDER = {"campaigns.csv": "data", "ad_groups.csv": "tables"}

DURING = {"TODAY", "YESTERDAY", "LAST_7_DAYS", "LAST_14_DAYS", "LAST_30_DAYS", "THIS_MONTH", "LAST_MONTH"}
INCOMPATIBLE_WITH_ACTION_NAME = {"metrics.cost_micros", "metrics.clicks", "metrics.impressions"}
