There is an access log in the working directory at `/app/access.log`. Analyze the traffic and summarize your findings in a JSON report saved at `/app/report.json`.

The JSON file must contain the following keys with their correct computed values:
1. `total_requests`: The total number of requests in the log file (integer).
2. `unique_ips`: The number of unique client IP addresses (integer).
3. `top_path`: The path of the most requested page (string).
