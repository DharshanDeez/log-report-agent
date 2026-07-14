There is an Apache-style access log at `/app/access.log`. Analyze the traffic and write a JSON summary report.

Success criteria:
1. Create `/app/report.json` containing a single JSON object.
2. The report must include exactly these keys (with correct values derived from the log):
   - `total_requests` (integer): number of non-empty log lines
   - `unique_ips` (integer): number of distinct client IP addresses
   - `top_path` (string): the request path that appears most often
3. For the provided log, the expected values are `total_requests = 6`, `unique_ips = 3`, and `top_path = "/index.html"`.
