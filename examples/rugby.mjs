// Upcoming NRL fixtures (the next 7 days).
// Usage: npm install apify-client && APIFY_TOKEN=<token> node rugby.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('scorefeed/rugby-data').call({ competitions: ['nrl'], status: ['scheduled'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const m of items) console.log(m.startTime, m.homeTeam, 'v', m.awayTeam);
