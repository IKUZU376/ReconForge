def generate_html_report(
    subdomains,
    live_hosts,
    endpoints,
    high,
    medium,
    low
):

    html = f"""
<!DOCTYPE html>
<html>
<head>
<title>ReconForge Report</title>

<style>

body {{
    font-family: Arial, sans-serif;
    margin: 40px;
}}

h1 {{
    color: #222;
}}

h2 {{
    margin-top: 30px;
}}

.high {{
    color: red;
}}

.medium {{
    color: orange;
}}

.low {{
    color: green;
}}

</style>

</head>
<body>

<h1>ReconForge Security Report</h1>

<h2>Executive Summary</h2>

<ul>
<li>Subdomains Found: {len(subdomains)}</li>
<li>Live Hosts Found: {len(live_hosts)}</li>
<li>Endpoints Found: {len(endpoints)}</li>
<li>High Risk Findings: {len(high)}</li>
<li>Medium Risk Findings: {len(medium)}</li>
<li>Low Risk Findings: {len(low)}</li>
</ul>

<h2 class="high">High Risk Findings</h2>

<ul>
"""

    for item in high:

        html += (
            f"<li>[{item['score']}] "
            f"{item['endpoint']}</li>"
        )

    html += "</ul>"

    html += """
<h2 class="medium">Medium Risk Findings</h2>
<ul>
"""

    for item in medium:

        html += (
            f"<li>[{item['score']}] "
            f"{item['endpoint']}</li>"
        )

    html += "</ul>"

    html += """
<h2 class="low">Low Risk Findings</h2>
<ul>
"""

    for item in low:

        html += (
            f"<li>[{item['score']}] "
            f"{item['endpoint']}</li>"
        )

    html += """
</ul>

</body>
</html>
"""

    with open(
        "reports/report.html",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html)
