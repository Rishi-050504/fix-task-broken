There is an Apache-style access log at /app/access.log. Parse it and write a summary
to /app/report.json as a JSON object with these fields: total_requests (the number of
requests in the log), unique_ips (the number of distinct client IP addresses), and
top_path (the single most-requested path).

Your output is correct when:
1. /app/report.json exists and contains valid JSON.
2. total_requests equals the actual number of requests in /app/access.log.
3. unique_ips equals the actual number of distinct client IPs.
4. top_path equals the actual most-requested path.