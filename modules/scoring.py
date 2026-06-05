def score_endpoint(endpoint):

    endpoint = endpoint.lower()

    score = 0

    if "admin" in endpoint:
        score += 20

    if "graphql" in endpoint:
        score += 15

    if "swagger" in endpoint:
        score += 15

    if "actuator" in endpoint:
        score += 15

    if "debug" in endpoint:
        score += 15

    if "internal" in endpoint:
        score += 12

    if "config" in endpoint:
        score += 10

    if "login" in endpoint:
        score += 5

    if "signin" in endpoint:
        score += 5

    if "api" in endpoint:
        score += 2

    return score


def categorize_findings(findings):

    high = []
    medium = []
    low = []

    for endpoint in findings:

        score = score_endpoint(endpoint)

        item = {
            "endpoint": endpoint,
            "score": score
        }

        if score >= 15:
            high.append(item)

        elif score >= 5:
            medium.append(item)

        else:
            low.append(item)

    return high, medium, low


def save_scored_findings(high, medium, low):

    with open(
        "output/high_risk_endpoints.txt",
        "w"
    ) as file:

        for item in high:

            file.write(
                f"[{item['score']}] "
                f"{item['endpoint']}\n"
            )

    with open(
        "output/medium_risk_endpoints.txt",
        "w"
    ) as file:

        for item in medium:

            file.write(
                f"[{item['score']}] "
                f"{item['endpoint']}\n"
            )

    with open(
        "output/low_risk_endpoints.txt",
        "w"
    ) as file:

        for item in low:

            file.write(
                f"[{item['score']}] "
                f"{item['endpoint']}\n"
            )
