import sys

from modules.subdomains import (
    run_subfinder,
    save_subdomains
)

from modules.livehosts import (
    find_live_hosts,
    save_live_hosts
)

from modules.endpoints import (
    discover_endpoints,
    save_endpoints
)

from modules.filtering import (
    filter_endpoints
)

from modules.intelligence import (
    find_interesting_endpoints,
    save_findings
)

from modules.scoring import (
    categorize_findings,
    save_scored_findings
)

from modules.reporting import (
    generate_html_report
)


def main():

    if len(sys.argv) != 2:

        print("Usage:")
        print("python3 main.py <domain>")
        return

    domain = sys.argv[1]

    print(f"\nTarget: {domain}\n")

    # Module 1: Subdomain Enumeration

    subdomains = run_subfinder(domain)

    save_subdomains(subdomains)

    print(f"\n[+] Found {len(subdomains)} subdomains")

    print("Saved to output/subdomains.txt")

    # Module 2: Live Host Discovery

    live_hosts = find_live_hosts()

    save_live_hosts(live_hosts)

    print(f"\n[+] Found {len(live_hosts)} live hosts")

    print("Saved to output/live_hosts.txt")

    # Module 3: Endpoint Discovery

    endpoints = discover_endpoints()

    endpoints = filter_endpoints(
        endpoints,
        domain
    )

    save_endpoints(endpoints)

    print(f"\n[+] Found {len(endpoints)} endpoints")

    print("Saved to output/endpoints.txt")

    # Module 4: Recon Intelligence

    findings = find_interesting_endpoints(
        endpoints
    )

    save_findings(findings)

    print(
        f"\n[+] Interesting Endpoints Found: {len(findings)}"
    )

    print(
        "Saved to output/interesting_endpoints.txt"
    )

    # Module 5: Risk Scoring

    high, medium, low = categorize_findings(
        findings
    )

    save_scored_findings(
        high,
        medium,
        low
    )

    print(
        f"\n[+] High Risk Endpoints: {len(high)}"
    )

    print(
        f"[+] Medium Risk Endpoints: {len(medium)}"
    )

    print(
        f"[+] Low Risk Endpoints: {len(low)}"
    )

    # Module 6: HTML Reporting

    generate_html_report(
        subdomains,
        live_hosts,
        endpoints,
        high,
        medium,
        low
    )

    print(
        "\n[+] HTML Report Generated"
    )

    print(
        "Saved to reports/report.html"
    )


if __name__ == "__main__":
    main()
