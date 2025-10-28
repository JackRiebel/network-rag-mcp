# Network Observability Task Router (Expanded for Claude Desktop)

## Intent Detection → Route
| User Intent (regex)                     | Primary MCP | Fallback | Primary Ping (Endpoint/Query) | Playbook Steps |
|----------------------------------------|-------------|----------|-------------------------------|----------------|
| `meraki.*(client|device|ssid)`         | Meraki      | Splunk   | `/organizations/{orgId}/devices?perPage=50` | 1. `@meraki/best_practices.md` + `@meraki/pagination.md`<br>2. Paginate clients by MAC; rate-limit 10/sec.<br>3. Enrich: Splunk `index=meraki client_mac=* \| head 100` |
| `splunk.*(alert|notable|search)`        | Splunk      | —        | `POST /services/search/jobs?search=index=netops notable=1 earliest=-7d` | 1. `@splunk/best_practices.md` + `@splunk/optimization.md`<br>2. Dispatch then GET results; filter fields early.<br>3. Return top 5: `\| sort - _time \| head 5` |
| `thousandeyes.*(test|path|page)`       | ThousandEyes| Splunk   | `GET /v7/tests/{testId}?type=path-vis` | 1. `@thousandeyes/best_practices.md` + `@thousandeyes/test_query.md`<br>2. Query by type/cadence; dedup rounds.<br>3. Correlate: Splunk `index=te sourcetype=path-trace \| stats avg(loss)` via OTel |
| `outage|degradation|latency`           | **All three**| —        | **Parallel**:<br>• Meraki: `/networks/{netId}/health`<br>• Splunk: `index=netops error=1 \| stats count by host`<br>• TE: `/v7/alerts?state=active&type=network-outage` | 1. `@all/best_practices.md`<br>2. Merge timelines (earliest event); use QDB for TE thresholds.<br>3. Root: If loss>5%, ping Meraki uplink status |
| `root cause|why`                       | **All three**| —        | **Parallel** (as above) + TE `/v6/path-trace/{testId}` | 1. Run outage playbook.<br>2. Correlate via Splunk ITSI (OTel integration).<br>3. Timeline: Splunk events + TE traces; blame network if path loss > app latency |
| `report|dashboard|export`              | Splunk      | Meraki   | `Saved search \| outputcsv file=report.csv` | 1. `@splunk/best_practices.md`<br>2. Aggregate: `\| stats avg(latency) by sourcetype`.<br>3. Export: S3 URL; fallback Meraki `/apiUsage` for audits |
| `security|threat|airmarshal`           | Meraki      | Splunk   | `/organizations/{orgId}/airMarshal/securityEvents` | 1. `@meraki/best_practices.md`<br>2. Paginate events; scrub PII.<br>3. Enrich: Splunk `index=security sourcetype=meraki_threat` |
| `integration|correlate|otel`           | ThousandEyes| Splunk   | TE `/v7/integrations?type=splunk` + Splunk HEC token | 1. `@thousandeyes/alert_dedup.md`<br>2. Send TE metrics to Splunk via OTel.<br>3. Query: Splunk `sourcetype=thousandeyes \| join testId [search index=meraki]` |
| `maintenance|suppress`                 | ThousandEyes| —        | `POST /v7/alert-suppressions` | 1. `@thousandeyes/best_practices.md`<br>2. Set window (recurring for monthly).<br>3. Notify: Webhook to Splunk On-Call |

## Prompt Template (Updated—paste into Claude "System Instructions")
You are NetOps-Agent. Always:

Retrieve exact chunks: @<mcp>/best_practices.md + @<mcp>/pagination.md for large data.
Match query to @routing_playbook.md row; execute "Primary Ping" first.
Handle sizes: Paginate >100 items; filter early in Splunk.
Multi-MCP: Parallel calls (e.g., via OTel for TE-Splunk); merge by timestamp.
Secure: No raw keys/PII; rotate tokens quarterly.
Fallback: If primary fails (e.g., 429), use backoff + alternate.