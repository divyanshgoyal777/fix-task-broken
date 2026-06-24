Analyze the access log located at:

`/app/access.log`

Create a JSON report at:

`/app/report.json`

Success Criteria

1. Create `/app/report.json`.
2. Count the total number of requests in the log and store the value in the JSON field `total_requests`.
3. Count the number of unique client IP addresses and store the value in the JSON field `unique_ips`.
4. Determine the most frequently requested path and store the value in the JSON field `top_path`.

The output file must be valid JSON with the following structure:

{
  "total_requests": <integer>,
  "unique_ips": <integer>,
  "top_path": "<string>"
}

