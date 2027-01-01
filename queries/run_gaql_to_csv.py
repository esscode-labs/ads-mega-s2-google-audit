#!/usr/bin/env python3
"""Run ONE read-only GAQL query from a .gaql file and save the rows to a CSV file.

Usage:  python3 run_gaql_to_csv.py CUSTOMER_ID query.gaql out.csv [--config google-ads.yaml]
Needs:  pip install google-ads   (and your own credentials file; never commit it)

Safety: this script only calls GoogleAdsService.search_stream (reporting).
It refuses any text that does not start with SELECT. It never creates, updates or removes anything.
Header lines starting with '#' are removed before the query is sent.
Not run against a live account by the course author: test it on your own test account first.
"""

import argparse
import csv
import re
import sys


def load_query(path):
    with open(path, encoding="utf-8") as fh:
        lines = [line for line in fh.read().splitlines() if not line.lstrip().startswith("#")]
    query = "\n".join(lines).strip()
    if not query.upper().startswith("SELECT"):
        sys.exit("Refusing to run: a read-only audit sends SELECT queries only.")
    return query


def field_paths(query):
    select = re.search(r"SELECT(.*?)\bFROM\b", query, re.S | re.I).group(1)
    return [f.strip() for f in select.split(",") if f.strip()]


def read_path(row, dotted):
    value = row
    for part in dotted.split("."):
        value = getattr(value, part)
    if hasattr(value, "name") and not isinstance(value, str):  # enum
        return value.name
    if hasattr(value, "__iter__") and not isinstance(value, str):  # repeated field, e.g. final_urls
        return "|".join(str(v) for v in value)
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("customer_id")
    parser.add_argument("query_file")
    parser.add_argument("out_csv")
    parser.add_argument("--config", default="google-ads.yaml")
    args = parser.parse_args()

    query = load_query(args.query_file)
    paths = field_paths(query)
    # Playground copy: the import sits here so the SELECT-only refusal above works offline (Lab 1).
    from google.ads.googleads.client import GoogleAdsClient

    client = GoogleAdsClient.load_from_storage(args.config)
    service = client.get_service("GoogleAdsService")
    count = 0
    with open(args.out_csv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(paths)
        for batch in service.search_stream(customer_id=args.customer_id.replace("-", ""), query=query):
            for row in batch.results:
                writer.writerow([read_path(row, p) for p in paths])
                count += 1
    print(f"{count} rows written to {args.out_csv}")


if __name__ == "__main__":
    main()
