# Every men's singles match at the 2025 Grand Slams.
# Usage: pip install apify-client && APIFY_TOKEN=<token> python tennis.py
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("scorefeed/tennis-data").call(run_input={
    "startDate": "2025-01-01",
    "endDate": "2025-12-31",
    "draws": ["mens-singles"],
    "grandSlamsOnly": True,
})
for match in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(match["tournamentName"], match["round"], match["summary"])
