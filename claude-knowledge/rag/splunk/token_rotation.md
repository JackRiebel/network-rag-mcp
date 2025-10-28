# Splunk Token Best Practices
- HEC: Create per-index; associate with indexes for routing.
- REST: `curl -k -u admin:pass https://splunk:8089/services/auth/login`.
- Rotate: Script quarterly; monitor via `| rest /services/authentication/users`.