# All Super Rugby Pacific results of 2025.
# Usage: pip install apify-client && APIFY_TOKEN=<token> python rugby.py
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("scorefeed/rugby-data").call(run_input={
    "competitions": ["super-rugby-pacific"],
    "startDate": "2025-01-01",
    "endDate": "2025-12-31",
    "status": ["finished"],
    "includeTimeline": False,
})
for m in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(m["startTime"][:10], m["homeTeam"], m["homeScore"], "-", m["awayScore"], m["awayTeam"])
