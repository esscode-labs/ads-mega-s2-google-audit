# GAQL engine: mapping and supported subset

The engine runs the course's `.gaql` files over synthetic CSVs, offline, read-only, stdlib only.
It is a teaching tool, not a GAQL implementation: it supports exactly what the 24 course queries use.

## Supported GAQL

| Part | Supported |
|---|---|
| Comments | lines starting with `#` are stripped (the course header lines) |
| `SELECT` | a comma-separated list of fields |
| `FROM` | the resources in the table below |
| `WHERE` | conditions joined by `AND` (no `OR`, as in GAQL): `=`, `!=`, `<>`, `>`, `>=`, `<`, `<=`, `IN (...)`, `NOT IN`, `LIKE` / `NOT LIKE` (`%` and `_`), `BETWEEN a AND b`, `DURING NAME` |
| `segments.date` | `BETWEEN 'YYYY-MM-DD' AND 'YYYY-MM-DD'` and `DURING TODAY, YESTERDAY, LAST_7_DAYS, LAST_14_DAYS, LAST_30_DAYS, THIS_MONTH, LAST_MONTH`. Any other name (for example `LAST_90_DAYS`) gives the API-style error |
| `ORDER BY` | several fields, `ASC` / `DESC` (empty values last) |
| `LIMIT n` | after sorting |
| Literals | `'text'`, numbers, `TRUE` / `FALSE` |
| Refused | anything that does not start with `SELECT` |

"Today" in the playground is fixed at 2026-12-25 (override: `GAQL_TODAY=YYYY-MM-DD`), so `LAST_30_DAYS` is 2026-11-25 to 2026-12-24 and the output never changes.
Values are returned as stored: money stays in micros, shares are fractions (0.41 = 41%).

## Resource to CSV

CSV files in `data/` are the course files. Files in `gaql_engine/tables/` are derived from them by `python -m gaql_engine.build_tables` (deterministic) for queries that need a finer grain or a resource that has no course CSV. Every derived table adds up to the course CSVs (checked by the tests).

| `FROM` | CSV | Notes |
|---|---|---|
| `customer` | `data/account_info.csv` | `customer_id`, `descriptive_name`, `currency_code`, `time_zone` are mapped to `customer.*` |
| `campaign` | `data/campaigns.csv` (+ `tables/campaign_values.csv`) | attributes, budget, 30-day metrics, impression shares, `metrics.conversions_value` (derived: 1.0 per conversion) |
| `campaign` + `segments.date` | `tables/daily.csv` | 5 campaigns x 30 days (150 rows); the paused campaign has no spend and no rows |
| `campaign` + `segments.day_of_week` | `tables/day_of_week.csv` | campaign x weekday |
| `campaign` + `segments.hour` | `tables/hours.csv` | campaign x hour (account time zone); no conversions in hours 0-4 |
| `campaign` + `segments.device` / `segments.ad_network_type` | `data/devices.csv` | the four search campaigns |
| `campaign` + `segments.conversion_action_name` | `data/conversion_actions.csv` | account-wide; a `campaign.status` filter is accepted and not applied (note printed) |
| `ad_group` | `tables/ad_groups.csv` | ad groups with 30-day metrics summed from `search_terms.csv`; includes a paused-campaign group and a REMOVED group |
| `ad_group_ad` | `data/ads.csv` + `tables/ads_extra.csv` | ad type, review status and metrics (ad group metrics split between its ads; the disapproved ad has none) |
| `keyword_view` | `data/keywords.csv` | `ad_group_criterion.status` is always `ENABLED` |
| `search_term_view` | `data/search_terms.csv` | |
| `campaign_criterion` | `tables/negatives.csv` | existing negative keywords, including one REMOVED and one in the paused campaign |
| `campaign_asset` | `tables/campaign_assets.csv` | sitelinks, callouts, snippets; some campaigns miss extras |
| `geographic_view` | `tables/geo.csv` | country level; totals equal all campaigns |
| `conversion_action` | `data/conversion_actions.csv` (+ `tables/conversion_action_settings.csv`) | attribution model and lookback window are derived |

Parent fields work like in the API: a child resource can select `campaign.*`, `campaign_budget.*` and (for ads, keywords, search terms) `ad_group.*`. The engine joins them from `campaigns.csv` / `ad_groups.csv` by id or name.

## Where the synthetic data differs from a live account (workarounds)

- **One 30-day snapshot.** Tables without a date column ignore the window of `segments.date` (a note is printed when the window is not the last 30 days). Only `daily.csv` really filters by date. Affects: `q04_filter_order_limit`, `q04_long_window_180d`, `q05_search_terms_180d`, `q08_*` when a custom `BETWEEN` is used.
- **Long windows (more than 60 days).** `keyword_view` and `search_term_view` return `metrics.conversions` from the column `conversions_180d`; cost and clicks stay at their 30-day values. `campaign` has no separate 180-day numbers: the 30-day values are returned (note printed). So `q05_search_terms_180d` lists the same terms as the 30-day query, with 180-day conversions: exactly what the lesson uses for the cross-check.
- **Conversions per action** are account-wide (see above); their total (256) includes the 14 local-services leads, while the lessons' 242 is the four search campaigns.
- **Incompatible fields** are rejected with the API's wording: `segments.conversion_action_name` with `metrics.cost_micros`, `metrics.clicks` or `metrics.impressions`; any `metrics.*` or `segments.*` with `FROM conversion_action`.
- **Different grains cannot be mixed.** `segments.date` with `segments.device`, or `segments.hour` with `segments.day_of_week`, are not available together: the engine says that fields cannot be combined.
- **Unsupported fields** give an error that names the field and lists the supported ones for the resource.
- The course note that `campaign.status` "must be in the SELECT list" for `FROM campaign_asset` is not enforced.
