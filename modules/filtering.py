def filter_endpoints(endpoints, domain):

    filtered = []

    for endpoint in endpoints:

        if domain in endpoint:

            filtered.append(endpoint)

    return list(set(filtered))
