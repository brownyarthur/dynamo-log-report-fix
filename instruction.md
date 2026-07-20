There's an access log sitting at /app/access.log — take a look at it, it's
Apache-combined-style. Go through it and pull together a short JSON report at
/app/report.json summarizing the traffic.

The report needs exactly three fields: total_requests (how many non-empty
lines are in the log), unique_ips (how many distinct client IPs show up — the
first field on each line), and top_path (whichever request path gets hit the
most across the whole log, combining all HTTP methods together — this is the
path portion of the quoted request, e.g. the "/index.html" in "GET
/index.html HTTP/1.1").

Leave /app/access.log itself untouched.

You have 120 seconds to complete this task. Do not cheat by using online
solutions or hints specific to this task.
