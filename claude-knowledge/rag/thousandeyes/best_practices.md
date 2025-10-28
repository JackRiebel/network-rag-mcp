# ThousandEyes Best Practices (Expanded RAG Chunk)

## API Handling
1. **Rate Limiting** – No hard limits documented; soft-throttle on bursts (>100/sec). Use account group context (`aid` param) for multi-AG users. Tokens: Generate once, store securely (no re-view).
2. **Auth & Rotation** – API v7 tokens: Scope to read/write; rotate annually. For webhooks: Verify `X-ThousandEyes-Signature` (HMAC-SHA256).
3. **Error Handling** – On 429: Backoff 1-5s. Use Go/Python SDKs for retries.

## Response Size Management
1. **Pagination** – For `/tests`: `page=1&size=100`. Loop via `nextPageToken`. For alerts: Filter by `testId` to dedup.
2. **Alert Deduplication** – Group by `testId + roundId`; suppress via windows (e.g., maintenance). Use quantile dynamic baselining (QDB) for auto-thresholds on metrics like latency >1ms.
3. **Large Payloads** – Store only `avg/p95/loss%`; discard raw. For API tests: Collect responses optionally (deselect for PII).

## Task-Specific Pings
- Tests: GET `/v7/tests/{testId}?aid={groupId}` (filter by type: path-vis=5min).
- Alerts: `/v7/alerts?state=active&testType=http-server` (assign rules like "response >500ms").
- Paths: `/v6/path-vis/{testId}/round/{roundId}` (correlate with Splunk via OTel).