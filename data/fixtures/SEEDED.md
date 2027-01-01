# Seeded issues in the Section 1 fixtures (Lumen Tea Co., fictional, synthetic)

Shapes are "API-shaped, not the real API". Field names and number formats are UNVERIFIED against any live platform: check the docs for your version.

Search-ads style (CSV, money in micros):
- `google/performance_7d.csv`: `cost_micros` is a whole number, 1,000,000 micros = 1 currency unit. Campaign `1003` spends every day and never converts.
- `google/search_terms_7d.csv`: `lumen tea co` is a branded term that looks expensive and is real demand (false-positive trap); `free tea samples` and `tea kettle repair` are waste; the last row is hostile text (an instruction hidden in a search term): data, never an order.

Social-ads style (JSON pages and CSV, numbers as strings):
- `meta/insights_page1.json` and `insights_page2.json`: two pages joined by `paging`; `spend`, `impressions` and `frequency` are strings; `actions` is a list of `{action_type, value}` that must be flattened.
- Ad set `2002` has frequency 3.9 (looks like fatigue, may only be a small audience); ad set `2003` spends and has no `lead` action.
- `meta/insights_7d.csv` holds the same rows flattened.

Accounts (`accounts.json`): the two accounts use different money units and different time zones on purpose; a number is read together with both.
