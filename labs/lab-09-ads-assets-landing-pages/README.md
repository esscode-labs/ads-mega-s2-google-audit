# Lab 9: ads, assets and landing pages

Lesson 2.9 of the course 'Read-Only Audit and Account Security'. About 10 minutes. Work in this folder; run commands from the playground root.

## Task

1. Run `python -m gaql_engine queries/q07_disapproved_ads.gaql`, `queries/q07_ad_strength.gaql`, `queries/q07_ad_urls.gaql` and `queries/q07_campaign_assets.gaql`, and open `data/ads.csv` (the column `final_url_http_status_checked_by_you` stands for your own check).
2. In `answer.csv` list every ad with a status or strength problem (limited, disapproved, POOR): `ad_id`, `problem`, `what_to_check_next`.
3. For each ad group check that at least one fully approved ad is left (`ad_groups_without_approved_ad`). Name the poor-strength ad that deserves a rewrite proposal and the data you need to decide (`rewrite_candidate`, `data_needed`).
4. In `pages.csv` list the ads whose final URL did not return 200 or lands on the homepage although the ad group is narrow. For each, write two sentences in `why` and fill `money_or_opportunity`. Write the rule in `money_rule`.

## Expected result

4 ads with status or strength problems; 3 ads with page problems; money spent and opportunity lost kept in separate columns.

## Check yourself

```
python -m checks lab-09
```

The reference solution is in `solutions/lab-09-ads-assets-landing-pages/`: open it after you pass the check.
