An Apache-style access log is available at `/app/access.log`. Parse it and write the summary report to `/app/report.json`.

Success criteria:

1. Write the report file at `/app/report.json`.
2. The report file must contain a single valid JSON object.
3. The JSON object must contain exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
4. `total_requests` must be the integer count of non-empty log lines in `/app/access.log`.
5. `unique_ips` must be the integer count of distinct client IP addresses, where the client IP is the first whitespace-separated field on each log line.
6. `top_path` must be the string request path that appears most often across all HTTP request lines.

Do not modify `/app/access.log`.

you have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
