"""Append daily Search Console stats per query to a CSV file.

Usage: fetch_search_analytics.py <csv-path>

Env:
  ACCESS_TOKEN  OAuth token with the webmasters.readonly scope
  SITE_URL      Search Console property, e.g. sc-domain:torabit.dev
"""

import csv
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

FIELDS = ["date", "query", "clicks", "impressions", "ctr", "position"]
# Search Console finalizes a day's data about two days later. Re-fetching a
# window that overlaps earlier runs fills in days a previous run missed.
LOOKBACK_DAYS = 14
FINALIZE_LAG_DAYS = 2
ROW_LIMIT = 25000


def fetch_rows(token, site_url, start_date, end_date):
    endpoint = (
        "https://www.googleapis.com/webmasters/v3/sites/"
        + urllib.parse.quote(site_url, safe="")
        + "/searchAnalytics/query"
    )
    rows = []
    start_row = 0
    while True:
        body = {
            "startDate": start_date.isoformat(),
            "endDate": end_date.isoformat(),
            "dimensions": ["date", "query"],
            "rowLimit": ROW_LIMIT,
            "startRow": start_row,
        }
        request = urllib.request.Request(
            endpoint,
            data=json.dumps(body).encode(),
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(request) as response:
            page = json.load(response).get("rows", [])
        rows.extend(page)
        if len(page) < ROW_LIMIT:
            return rows
        start_row += ROW_LIMIT


def to_record(row):
    date, query = row["keys"]
    return {
        "date": date,
        "query": query,
        "clicks": row["clicks"],
        "impressions": row["impressions"],
        "ctr": round(row["ctr"], 4),
        "position": round(row["position"], 2),
    }


def merge(existing, fetched):
    """Return records keyed by (date, query); fetched ones win."""
    merged = {(r["date"], r["query"]): r for r in existing}
    merged.update({(r["date"], r["query"]): r for r in fetched})
    return [merged[key] for key in sorted(merged)]


def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path, records):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(records)


def main():
    csv_path = sys.argv[1]
    today = datetime.date.today()
    end_date = today - datetime.timedelta(days=FINALIZE_LAG_DAYS)
    start_date = end_date - datetime.timedelta(days=LOOKBACK_DAYS)
    rows = fetch_rows(
        os.environ["ACCESS_TOKEN"], os.environ["SITE_URL"], start_date, end_date
    )
    fetched = [to_record(row) for row in rows]
    write_csv(csv_path, merge(read_csv(csv_path), fetched))
    print(f"fetched {len(fetched)} rows for {start_date}..{end_date}")


if __name__ == "__main__":
    main()
