def find_interesting_endpoints(endpoints):

    keywords = [
        "admin",
        "login",
        "signin",
        "graphql",
        "swagger",
        "api",
        "debug",
        "dashboard",
        "actuator",
        "config",
        "internal"
    ]

    findings = []

    for endpoint in endpoints:

        endpoint_lower = endpoint.lower()

        for keyword in keywords:

            if keyword in endpoint_lower:

                findings.append(endpoint)

                break

    return list(set(findings))


def save_findings(findings):

    with open("output/interesting_endpoints.txt", "w") as file:

        for finding in sorted(findings):

            file.write(finding + "\n")
