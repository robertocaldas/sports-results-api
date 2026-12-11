# Top 10 of every PGA Tour event in 2025, without hole-by-hole data.
# Usage: pip install apify-client && APIFY_TOKEN=<token> python golf.py
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("scorefeed/golf-data").call(run_input={
    "tours": ["pga"],
    "startDate": "2025-01-01",
    "endDate": "2025-12-31",
    "topN": 10,
    "includeHoleByHole": False,
})
for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["tournamentName"], row["position"], row["playerName"], row["toPar"])
