"""Every course query runs through the engine and gives the numbers the lessons state."""

import csv
import json
import subprocess
import sys
from pathlib import Path

import pytest

from gaql_engine import GaqlError, build_tables, run_file, run_query

ROOT = Path(__file__).resolve().parent.parent
QUERIES = sorted((ROOT / "queries").glob("*.gaql"))
M = 1_000_000


def rows(name):
    res = run_file(ROOT / "queries" / name)
    return [dict(zip(res.columns, r)) for r in res.rows]


def read(name):
    with open(ROOT / "data" / name, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def test_there_are_24_queries():
    assert len(QUERIES) == 24


@pytest.mark.parametrize("path", QUERIES, ids=lambda p: p.name)
def test_every_query_runs(path):
    res = run_file(path)
    assert res.columns and len(res.rows) > 0


def test_account_and_campaign_map():
    assert rows("q02_account_info.gaql")[0]["customer.time_zone"] == "America/Denver"
    cm = rows("q02_campaign_map.gaql")
    assert len(cm) == 6 and [r["campaign.name"] for r in cm] == sorted(r["campaign.name"] for r in cm)
    groups = rows("q02_ad_group_map.gaql")
    assert len(groups) == 9 and all(g["ad_group.status"] != "REMOVED" for g in groups)
    assert any(g["campaign.status"] == "PAUSED" and g["ad_group.status"] == "ENABLED" for g in groups)


def test_search_terms_waste_is_367_35():
    five = [
        r
        for r in rows("q05_search_terms_180d.gaql")
        if r["metrics.conversions"] == 0 and r["metrics.cost_micros"] >= 40 * M
    ]
    assert len(five) == 5 and round(sum(r["metrics.cost_micros"] for r in five) / M, 2) == 367.35
    thirty = [
        r
        for r in rows("q05_search_terms_waste.gaql")
        if r["metrics.conversions"] == 0 and r["metrics.cost_micros"] >= 40 * M
    ]
    assert len(thirty) == 6  # tea subscription deals converted in the 180-day window


def test_budget_limited_winner():
    r = {x["campaign.name"]: x for x in rows("q06_budget_limited.gaql")}
    assert len(r) == 4 and "Search - Winter Promo" not in r
    pt, gb = r["Search - Loose Leaf"], r["Search - Generic Broad"]
    assert pt["metrics.search_budget_lost_impression_share"] == 0.41
    assert (
        gb["metrics.search_budget_lost_impression_share"] == 0
        and gb["metrics.search_rank_lost_impression_share"] == 0.52
    )
    assert (
        pt["metrics.cost_micros"] / pt["metrics.conversions"]
        < gb["metrics.cost_micros"] / gb["metrics.conversions"] / 5
    )


def test_double_count_242_vs_135():
    search = [r for r in rows("q04_filter_order_limit.gaql")]
    assert sum(r["metrics.conversions"] for r in search) == 242
    leads = int(read("crm_leads_30d.csv")[0]["leads_30d"])
    assert leads == 135
    by_action = {r["segments.conversion_action_name"]: r for r in rows("q08_conversions_by_action.gaql")}
    assert by_action["Form Submit (site tag)"]["metrics.conversions"] == 112
    assert by_action["Form Submit (GA4 import)"]["metrics.conversions"] == 107
    assert by_action["Product Page View"]["metrics.all_conversions"] == 1430
    silent = [r for r in rows("q08_conversion_actions.gaql") if r["conversion_action.name"].startswith("Gift Card")]
    assert silent and silent[0]["conversion_action.primary_for_goal"] is True


def test_daily_trend_is_150_rows_and_adds_up():
    d = rows("q03_daily_trend.gaql")
    assert len(d) == 150
    camp = {c["campaign.name"]: c for c in read("campaigns.csv")}
    for name, c in camp.items():
        mine = [r for r in d if r["campaign.name"] == name]
        if int(c["metrics.clicks"]):
            assert sum(r["metrics.cost_micros"] for r in mine) == int(c["metrics.cost_micros"])
            assert sum(r["metrics.conversions"] for r in mine) == int(c["metrics.conversions"])


@pytest.mark.parametrize("table", ["day_of_week.csv", "hours.csv"])
def test_segment_tables_add_up(table):
    res = run_file(ROOT / "queries" / ("q06_day_of_week.gaql" if "day" in table else "q06_hour_of_day.gaql"))
    cost = sum(r[res.columns.index("metrics.cost_micros")] for r in res.rows)
    search = [
        c
        for c in read("campaigns.csv")
        if c["campaign.status"] == "ENABLED" and c["campaign.advertising_channel_type"] == "SEARCH"
    ]
    assert cost == sum(int(c["metrics.cost_micros"]) for c in search)


def test_geo_and_ad_tables_add_up():
    g = rows("q06_geo_country.gaql")
    assert sum(r["metrics.cost_micros"] for r in g) == sum(int(c["metrics.cost_micros"]) for c in read("campaigns.csv"))
    ads = rows("q07_ad_strength.gaql")
    assert {r["ad_group_ad.ad.id"] for r in ads} == {
        9001,
        9002,
        9003,
        9004,
        9005,
        9007,
        9008,
    }  # 9006 is disapproved: no impressions
    assert {r["ad_group_ad.ad.id"] for r in rows("q07_disapproved_ads.gaql")} == {9004, 9006}
    neg = rows("q05_existing_negatives.gaql")
    assert len(neg) == 5 and all(r["campaign.name"] != "Search - Winter Promo" for r in neg)


def test_device_segments_and_keywords():
    dev = rows("q06_device_network.gaql")
    assert len(dev) == 16 and dev[0]["metrics.cost_micros"] == max(r["metrics.cost_micros"] for r in dev)
    kw = rows("q05_keywords_cost.gaql")
    assert len(kw) == 12 and any(r["ad_group_criterion.quality_info.quality_score"] is None for r in kw)


@pytest.mark.parametrize(
    "text,needle",
    [
        ("UPDATE campaign SET status = 'PAUSED'", "SELECT queries only"),
        ("SELECT campaign.name FROM campaign WHERE segments.date DURING LAST_90_DAYS", "LAST_90_DAYS"),
        ("SELECT campaign.nme FROM campaign", "campaign.nme"),
        ("SELECT segments.conversion_action_name, metrics.cost_micros FROM campaign", "conversion_action_name"),
        ("SELECT metrics.clicks FROM conversion_action", "conversion_action"),
        ("SELECT campaign.name FROM campaign WHERE campaign.status = 'A' OR campaign.status = 'B'", "OR"),
        ("SELECT campaign.name FROM nowhere", "nowhere"),
        ("SELECT segments.date, segments.device FROM campaign", "cannot be combined"),
        ("SELECT campaign.name FROM campaign LIMIT x", "LIMIT"),
        ("SELECT campaign.name FROM campaign WHERE metrics.clicks > 'ten'", "single quotes"),
        ("", "empty"),
    ],
)
def test_user_mistakes_give_clear_errors(text, needle):
    with pytest.raises(GaqlError) as e:
        run_query(text)
    assert needle in str(e.value)


def test_where_operators_order_limit():
    r = run_query(
        "SELECT campaign.name FROM campaign WHERE campaign.name LIKE 'Search - G%' AND metrics.clicks >= 380 "
        "AND campaign.status IN ('ENABLED', 'PAUSED') ORDER BY metrics.clicks DESC LIMIT 1"
    )
    assert r.rows == [["Search - Generic Broad"]]
    r = run_query("SELECT campaign.name FROM campaign WHERE campaign.status != 'ENABLED'")
    assert r.rows == [["Search - Winter Promo"]]


def cli(*args):
    return subprocess.run([sys.executable, "-m", "gaql_engine", *args], capture_output=True, text=True, cwd=ROOT)


def test_cli_formats_and_errors(tmp_path):
    q = "queries/q03_first_report.gaql"
    assert "campaign.name" in cli(q).stdout and "(6 rows)" in cli(q).stdout
    assert cli(q, "--format", "csv").stdout.splitlines()[0].startswith("campaign.name,")
    assert len(json.loads(cli(q, "--format", "json").stdout)) == 6
    out = tmp_path / "x" / "o.csv"
    assert cli(q, "--format", "csv", "--out", str(out)).returncode == 0 and out.read_text().count("\n") == 7
    bad = tmp_path / "bad.gaql"
    bad.write_text("UPDATE campaign SET a = 1")
    r = cli(str(bad))
    assert r.returncode == 2 and "Traceback" not in r.stderr and "SELECT queries only" in r.stderr
    r = cli(str(tmp_path / "missing.gaql"))
    assert r.returncode == 2 and "Traceback" not in r.stderr


def test_derived_tables_are_deterministic(tmp_path, monkeypatch):
    monkeypatch.setattr(build_tables, "OUT", tmp_path)
    build_tables.main()
    for f in (ROOT / "gaql_engine" / "tables").glob("*.csv"):
        assert (tmp_path / f.name).read_bytes() == f.read_bytes(), f.name


def test_course_csvs_match_generator(tmp_path):
    subprocess.run([sys.executable, str(ROOT / "data" / "generate_sample_data.py"), str(tmp_path)], check=True)
    for f in ("campaigns.csv", "search_terms.csv", "keywords.csv", "devices.csv", "ads.csv", "conversion_actions.csv"):
        assert (tmp_path / f).read_bytes() == (ROOT / "data" / f).read_bytes(), f
