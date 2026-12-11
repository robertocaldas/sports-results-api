# Sports results API examples: tennis, golf and rugby

This repository shows how to get sports results as JSON or CSV from three actors on the [Apify Store](https://apify.com/store). An actor is a hosted program that you run through the Apify API. Each example below is a complete call that you can copy.

| Data | Actor | Price |
|---|---|---|
| ATP and WTA tennis results, live scores, schedules and rankings (back to 2015) | [scorefeed/tennis-data](https://apify.com/scorefeed/tennis-data) | $1 per 1,000 matches |
| PGA Tour, DP World Tour, LPGA, LIV and Korn Ferry leaderboards, with hole-by-hole scores | [scorefeed/golf-data](https://apify.com/scorefeed/golf-data) | $2 per 1,000 rows |
| Rugby union and NRL results, fixtures and live scores, with tries, cards and scoring timelines | [scorefeed/rugby-data](https://apify.com/scorefeed/rugby-data) | $3 per 1,000 matches |

The Apify free plan gives $5 of credit each month. That is enough for thousands of rows.

## Before you start

1. Make an Apify account at [apify.com](https://apify.com).
2. Copy your API token from Console > Settings > API & Integrations.
3. Set the token in your shell: `export APIFY_TOKEN=<your token>`.

## curl

Each call runs the actor, waits for it to finish, and prints the rows.

Tennis: every singles match of the 2025 Wimbledon finals weekend.

```sh
curl -s -X POST "https://api.apify.com/v2/acts/scorefeed~tennis-data/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"startDate":"2025-07-12","endDate":"2025-07-13","draws":["mens-singles","womens-singles"]}'
```

Golf: the top 10 of the 2025 Masters, with round scores.

```sh
curl -s -X POST "https://api.apify.com/v2/acts/scorefeed~golf-data/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"tours":["pga"],"startDate":"2025-04-10","endDate":"2025-04-13","topN":10,"includeHoleByHole":false}'
```

Rugby: all Six Nations matches of 2025.

```sh
curl -s -X POST "https://api.apify.com/v2/acts/scorefeed~rugby-data/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H 'content-type: application/json' \
  -d '{"competitions":["six-nations"],"startDate":"2025-01-01","endDate":"2025-12-31","includeTimeline":false}'
```

To get CSV, add `&format=csv` to the URL.

## Python

Install the client: `pip install apify-client`. Then run [examples/tennis.py](examples/tennis.py):

```python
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
```

[examples/golf.py](examples/golf.py) and [examples/rugby.py](examples/rugby.py) work the same way.

## JavaScript

Install the client: `npm install apify-client`. Then run [examples/rugby.mjs](examples/rugby.mjs):

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('scorefeed/rugby-data').call({ competitions: ['nrl'], status: ['scheduled'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const m of items) console.log(m.startTime, m.homeTeam, 'v', m.awayTeam);
```

## AI agents

You can call these actors from Claude, ChatGPT or another agent through the [Apify MCP server](https://mcp.apify.com). Add `scorefeed/tennis-data`, `scorefeed/golf-data` or `scorefeed/rugby-data` to the server's actor list. Then ask a question such as "Who won the men's final at each Grand Slam in 2025?"

## Input fields

Each actor's Store page lists every input field and output field: [tennis](https://apify.com/scorefeed/tennis-data), [golf](https://apify.com/scorefeed/golf-data), [rugby](https://apify.com/scorefeed/rugby-data).

## Notes

The actors read public data from ESPN. They are not affiliated with ESPN, the ATP, the WTA, the PGA Tour or any rugby competition. To report a problem, open an issue on the Issues tab of the actor's Store page.

The examples in this repository are under the MIT license.
