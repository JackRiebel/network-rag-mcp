#!/usr/bin/env python3
"""
Script to populate the knowledge base with content from the RAG document
"""

from pathlib import Path

# All the file contents from the document
FILES_CONTENT = {
    "rag/meraki/dashboards.json": '''[
  {
    "id": "1234",
    "category": "Connectivity",
    "type": "Poor connectivity to the Meraki cloud",
    "severity": "info",
    "scope": {
      "devices": [
        {
          "url": "https://n1.meraki.com//n//manage/nodes/new_list/000000000000",
          "name": "My AP",
          "productType": "switch",
          "serial": "Q234-ABCD-5678",
          "mac": "00:11:22:33:44:55",
          "lldp": {
            "portId": "1"
          },
          "clients": [
            {
              "mac": "22:33:44:55:66:77"
            }
          ]
        }
      ],
      "applications": [
        {
          "url": "https://n1.meraki.com//n//manage/nodes/list",
          "name": "Application on application server"
        }
      ],
      "peers": [
        {
          "url": "https://n1.meraki.com//n//manage/nodes/list",
          "network": {
            "name": "Main Office",
            "id": "N_24329156"
          }
        }
      ]
    }
  }
]''',

    "rag/meraki/api_schemas.yaml": '''type: array
items:
  type: object
  properties:
    name:
      type: string
      description: Name of the device
    lat:
      type: number
      format: float
      description: Latitude of the device
    lng:
      type: number
      format: float
      description: Longitude of the device
    address:
      type: string
      description: Physical address of the device
    notes:
      type: string
      description: Notes for the device, limited to 255 characters
    tags:
      type: array
      items:
        type: string
      description: List of tags assigned to the device
    networkId:
      type: string
      description: ID of the network the device belongs to
    serial:
      type: string
      description: Serial number of the device
    model:
      type: string
      description: Model of the device
    imei:
      type: string
      description: IMEI of the device, if applicable
    mac:
      type: string
      description: MAC address of the device
    lanIp:
      type: string
      description: LAN IP address of the device
    firmware:
      type: string
      description: Firmware version of the device
    productType:
      type: string
      description: Product type of the device
    details:
      type: array
      items:
        type: object
        properties:
          name:
            type: string
            description: Additional property name
          value:
            type: string
            description: Additional property value
      description: Additional device information''',

    "rag/meraki/best_practices.md": '''# Meraki Best Practices (Expanded RAG Chunk)

## API Handling
1. **Rate Limiting** – 10 calls/sec per org (up from 5 in 2021); burst up to 20 in first sec, then 10 QPS. Monitor `X-RateLimit-Remaining` header. On 429: Sleep per `Retry-After` (1-10 min); use exponential backoff (e.g., 2^attempt sec). Official Python SDK auto-retries—prefer it over raw requests.
2. **Auth & Token Rotation** – Use org-scoped API keys; rotate quarterly via dashboard. Store in env vars/Vault—never hardcode. MSP keys rate-limit per org_id, not key.
3. **Error Handling** – Log 4xx/5xx with context (e.g., orgId). For bursts: Space calls 100ms+ in scripts (e.g., Postman runners).

## Response Size Management
1. **Pagination** – Use RFC5988 Link headers (`next`, `prev`); set `perPage=100` max (default 50). Loop with `startingAfter` (timestamp/ID) for time/ID-based paging. For large orgs (>200 nets): Paginate `/organizations/{orgId}/networks` to avoid timeouts.
2. **Data Retention & Chunking** – API holds 30d; export >30d to S3. Scrub PII (MAC/IP) pre-ingest; validate vs `api_schemas.yaml`.
3. **Large Payloads** – For `/devices` lists: Filter by `tags` or `productType` to <1k items. Use API Analytics Dashboard (new in 2025) to audit usage and trim wasteful calls.

## Task-Specific Pings
- Outages: `/networks/{netId}/health` (loss/latency).
- Clients: `/networks/{netId}/clients` (paginate by timespan).
- Devices: `/organizations/{orgId}/devices/statuses` (status only, not full configs).''',

    "rag/meraki/pagination.md": '''# Meraki Pagination Guide
- Headers: Parse `Link: <url>; rel="next"` for loops.
- Params: `perPage=50&startingAfter={last_id}`.
- Best: Batch in parallel (e.g., 5 threads) but respect 10 QPS.
- Pitfall: Time-based paging for events—use `t0`/`t1` UTC.''',

    "rag/meraki/rate_limits.md": '''# Meraki Rate Limits
- Org: 10/sec, 86k/day.
- IP: 100/sec global.
- Handle 429: `time.sleep(int(headers['Retry-After']))`.
- Scale: Use SDK for auto-backoff; monitor via `/organizations/{orgId}/apiUsage`.''',

    "rag/splunk/notable_events.json": '''{
  "_time": "2023-10-01T12:00:00.000-07:00",
  "host": "webserver1",
  "source": "/var/log/access.log",
  "sourcetype": "access_combined",
  "src": "10.9.8.7",
  "dst": "10.9.8.6",
  "action": "login",
  "status": 200,
  "_raw": "10.9.8.7 - - [01/Oct/2023:12:00:00 -0700] \\"GET /index.html HTTP/1.1\\" 200 1234"
}''',

    "rag/splunk/search_syntax.md": '''# Splunk Search Syntax Examples

1. Field-value pair matching: `src=10.9.8.7 dst=10.9.8.6`
2. Using boolean and comparison operators: `code=10 OR code=29 host!=localhost xqp>5` (or equivalently using IN: `code IN (10,29) host!=localhost xqp>5`)
3. Using wildcards: `status=4*`
4. Using the IN operator: `action IN (addtocart, purchase)`
5. Using NOT or != comparisons: `NOT fieldA="value2"` or `fieldA!="value2"`
6. CIDR matching: `ip="10.10.10.0/24"` (for IPv4) or `ip="2001:db8::/32"` (for IPv6)
7. Quoted phrases and keywords: `"database error"` or `error "AND"`
8. With TERM(): `TERM(error login)` (to match as a single term)
9. With CASE(): `CASE(error)` (for case-sensitive matching)''',

    "rag/splunk/best_practices.md": '''# Splunk Best Practices (Expanded RAG Chunk)

## API Handling
1. **Search Dispatch** – POST to `/services/search/jobs` first, then GET `/results`. Add `earliest=-7d@d` to limit range (default alltime = slow). Use `exec_mode=oneshot` for simple queries.
2. **Auth & Token Rotation** – HEC tokens: Rotate >90d via Vault; restart Splunk if compromised. For REST: Session tokens expire 1h—refresh via `/services/auth/login`.
3. **Error Handling** – On timeouts: Use `maxresults=1000`; monitor job inspector for `optimizedSearch` failures.

## Response Size Management
1. **Optimization** – Filter early: `index=netops host=meraki | head 100`. Avoid >7d windows; use `summary indexing` for aggregates. Tokens in dashboards: Update only child searches.
2. **Large Responses** – Set `output_mode=json&count=0` for metadata only. For events: `| fields event_id,severity` to trim. Poor data quality (e.g., bad timestamps) spikes scanCount—fix at ingest.
3. **Data Hygiene** – Use `TIME_PREFIX`/`TIME_FORMAT` for accurate ordering. Offboard unused logs; apps on local SSD, not NFS.

## Task-Specific Pings
- Alerts: `| search index=netops notable=1 | sort - _time`.
- Correlations: `index=meraki sourcetype=thousandeyes | stats avg(latency) by host`.
- Reports: Saved searches → CSV via `| outputcsv` (limit 10k rows).''',

    "rag/splunk/optimization.md": '''# Splunk Search Optimization
- Early Filter: `sourcetype=access_* status=200` before transforms.
- Metrics: Lower scanCount via job inspector; aim <1M events.
- Dashboards: Tokens for dynamic filters—e.g., `$token$ | search host=$host$`.
- Scale: For large datasets, use data models + accelerated summaries.''',

    "rag/splunk/token_rotation.md": '''# Splunk Token Best Practices
- HEC: Create per-index; associate with indexes for routing.
- REST: `curl -k -u admin:pass https://splunk:8089/services/auth/login`.
- Rotate: Script quarterly; monitor via `| rest /services/authentication/users`.''',

    "rag/thousandeyes/tests.json": '''{
  "test": [
    {
      "enabled": 1,
      "testId": 1586,
      "testName": "API network test addition for www.thousandeyes.com",
      "interval": 300,
      "server": "www.thousandeyes.com:80",
      "agents": [
        {
          "agentId": 113,
          "agentName": "Bucharest, Romania",
          "location": "Bucuresti, Romania",
          "countryId": "RO",
          "ipAddress": "89.36.27.146",
          "prefix": "89.36.24.0/21",
          "network": "HOSTWAY ROMANIA SRL (AS 39756)",
          "public": 1
        }
      ],
      "createdBy": "Dave Fraleigh (dave@thousandeyes.com)",
      "createdDate": "2013-06-12 01:22:40"
    }
  ]
}''',

    "rag/thousandeyes/alerts.yaml": '''eventId: '446192921-119034123'
alert:
  severity: Major
  dateStartZoned: '2022-05-02 17:20:00 UTC'
  apiLinks:
    - rel: related
      href: 'https://api.thousandeyes.com/v4/tests/2854771'
    - rel: data
      href: 'https://api.thousandeyes.com/v4/web/http-server/2854771'
  testLabels: []
  active: 1
  ruleExpression: Response Time ≥ 0 ms
  type: HTTP Server
  ruleAid: 11626
  agents:
    - dateStart: '2022-05-02 17:20:00'
      active: 1
      metricsAtStart: 'Response Time: 510 ms'
      metricsAtEnd: ''
      permalink: 'https://app.thousandeyes.com/alerts/list/?__a=11626&alertId=119034123&agentId=3'
      agentId: 3
      agentName: Singapore
    - dateStart: '2022-05-02 17:20:00'
      active: 1
      metricsAtStart: 'Response Time: 81 ms'
      metricsAtEnd: ''
      permalink: 'https://app.thousandeyes.com/alerts/list/?__a=11626&alertId=119034123&agentId=4'
      agentId: 4
      agentName: 'Tokyo, Japan'
    - dateStart: '2022-05-02 17:20:00'
      active: 1
      metricsAtStart: 'Response Time: 286 ms'
      metricsAtEnd: ''
      permalink: 'https://app.thousandeyes.com/alerts/list/?__a=11626&alertId=119034123&agentId=27674'
      agentId: 27674
      agentName: 'Austin, TX'
  testTargetsDescription:
    - 'http://google.com'
  violationCount: 3
  dateStart: '2022-05-02 17:20:00'
  ruleName: 'AI - AG - Http - Webhook Sample'
  testId: 2854771
  alertId: 119034123
  ruleId: 4735623
  permalink: 'https://app.thousandeyes.com/alerts/list/?__a=11626&alertId=119034123'
  testName: 'AI - AG - Http - Webhook Sample'
eventType: ALERT_NOTIFICATION_TRIGGER''',

    "rag/thousandeyes/best_practices.md": '''# ThousandEyes Best Practices (Expanded RAG Chunk)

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
- Paths: `/v6/path-vis/{testId}/round/{roundId}` (correlate with Splunk via OTel).''',

    "rag/thousandeyes/alert_dedup.md": '''# ThousandEyes Alert Management
- Rules: Reusable; assign via `/v7/alert-rules/{id}/tests`.
- Suppression: One-time/recurring windows for maintenance.
- QDB: Auto-adjusts thresholds (e.g., latency > p95 + 3*IQR).
- Volume: Limit notifications to severity>INFO; integrate with Splunk for correlation.''',

    "rag/thousandeyes/test_query.md": '''# ThousandEyes Test Querying
- By Task: Outages → `/v7/tests?type=network-outage`.
- Protocols: Match app (TCP for prod-like; ICMP fallback).
- Cadence: Business hrs=1min, off-peak=15min.
- Assertions: HTTP 200 default; add regex for content.''',

    "playbooks/routing_playbook.md": '''# Network Observability Task Router (Expanded for Claude Desktop)

## Intent Detection → Route
| User Intent (regex)                     | Primary MCP | Fallback | Primary Ping (Endpoint/Query) | Playbook Steps |
|----------------------------------------|-------------|----------|-------------------------------|----------------|
| `meraki.*(client|device|ssid)`         | Meraki      | Splunk   | `/organizations/{orgId}/devices?perPage=50` | 1. `@meraki/best_practices.md` + `@meraki/pagination.md`<br>2. Paginate clients by MAC; rate-limit 10/sec.<br>3. Enrich: Splunk `index=meraki client_mac=* \\| head 100` |
| `splunk.*(alert|notable|search)`        | Splunk      | —        | `POST /services/search/jobs?search=index=netops notable=1 earliest=-7d` | 1. `@splunk/best_practices.md` + `@splunk/optimization.md`<br>2. Dispatch then GET results; filter fields early.<br>3. Return top 5: `\\| sort - _time \\| head 5` |
| `thousandeyes.*(test|path|page)`       | ThousandEyes| Splunk   | `GET /v7/tests/{testId}?type=path-vis` | 1. `@thousandeyes/best_practices.md` + `@thousandeyes/test_query.md`<br>2. Query by type/cadence; dedup rounds.<br>3. Correlate: Splunk `index=te sourcetype=path-trace \\| stats avg(loss)` via OTel |
| `outage|degradation|latency`           | **All three**| —        | **Parallel**:<br>• Meraki: `/networks/{netId}/health`<br>• Splunk: `index=netops error=1 \\| stats count by host`<br>• TE: `/v7/alerts?state=active&type=network-outage` | 1. `@all/best_practices.md`<br>2. Merge timelines (earliest event); use QDB for TE thresholds.<br>3. Root: If loss>5%, ping Meraki uplink status |
| `root cause|why`                       | **All three**| —        | **Parallel** (as above) + TE `/v6/path-trace/{testId}` | 1. Run outage playbook.<br>2. Correlate via Splunk ITSI (OTel integration).<br>3. Timeline: Splunk events + TE traces; blame network if path loss > app latency |
| `report|dashboard|export`              | Splunk      | Meraki   | `Saved search \\| outputcsv file=report.csv` | 1. `@splunk/best_practices.md`<br>2. Aggregate: `\\| stats avg(latency) by sourcetype`.<br>3. Export: S3 URL; fallback Meraki `/apiUsage` for audits |
| `security|threat|airmarshal`           | Meraki      | Splunk   | `/organizations/{orgId}/airMarshal/securityEvents` | 1. `@meraki/best_practices.md`<br>2. Paginate events; scrub PII.<br>3. Enrich: Splunk `index=security sourcetype=meraki_threat` |
| `integration|correlate|otel`           | ThousandEyes| Splunk   | TE `/v7/integrations?type=splunk` + Splunk HEC token | 1. `@thousandeyes/alert_dedup.md`<br>2. Send TE metrics to Splunk via OTel.<br>3. Query: Splunk `sourcetype=thousandeyes \\| join testId [search index=meraki]` |
| `maintenance|suppress`                 | ThousandEyes| —        | `POST /v7/alert-suppressions` | 1. `@thousandeyes/best_practices.md`<br>2. Set window (recurring for monthly).<br>3. Notify: Webhook to Splunk On-Call |

## Prompt Template (Updated—paste into Claude "System Instructions")
You are NetOps-Agent. Always:

Retrieve exact chunks: @<mcp>/best_practices.md + @<mcp>/pagination.md for large data.
Match query to @routing_playbook.md row; execute "Primary Ping" first.
Handle sizes: Paginate >100 items; filter early in Splunk.
Multi-MCP: Parallel calls (e.g., via OTel for TE-Splunk); merge by timestamp.
Secure: No raw keys/PII; rotate tokens quarterly.
Fallback: If primary fails (e.g., 429), use backoff + alternate.'''
}

def populate_knowledge_base():
    """Populate the knowledge base with content"""
    base_path = Path(__file__).parent / "claude-knowledge"
    
    if not base_path.exists():
        print("❌ Knowledge base directory doesn't exist. Run setup.py first!")
        return
    
    print("Populating knowledge base with content...")
    
    for file_path, content in FILES_CONTENT.items():
        full_path = base_path / file_path
        
        # Create parent directories if they don't exist
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write content
        with open(full_path, 'w') as f:
            f.write(content)
        
        print(f"✓ Populated: {file_path}")
    
    print("\n✅ Knowledge base populated successfully!")
    print("\nNext steps:")
    print("1. Review the files in claude-knowledge/ and customize as needed")
    print("2. Install dependencies: pip install -r requirements.txt")
    print("3. Configure Claude Desktop (see README.md)")
    print("4. Restart Claude Desktop")

if __name__ == "__main__":
    populate_knowledge_base()
