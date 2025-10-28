# Splunk Search Syntax Examples

1. Field-value pair matching: `src=10.9.8.7 dst=10.9.8.6`
2. Using boolean and comparison operators: `code=10 OR code=29 host!=localhost xqp>5` (or equivalently using IN: `code IN (10,29) host!=localhost xqp>5`)
3. Using wildcards: `status=4*`
4. Using the IN operator: `action IN (addtocart, purchase)`
5. Using NOT or != comparisons: `NOT fieldA="value2"` or `fieldA!="value2"`
6. CIDR matching: `ip="10.10.10.0/24"` (for IPv4) or `ip="2001:db8::/32"` (for IPv6)
7. Quoted phrases and keywords: `"database error"` or `error "AND"`
8. With TERM(): `TERM(error login)` (to match as a single term)
9. With CASE(): `CASE(error)` (for case-sensitive matching)