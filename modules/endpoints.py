import subprocess


def discover_endpoints():

    print("[+] Running Katana...")

    result = subprocess.run(
        [
            "katana",
            "-list",
            "output/live_hosts.txt",
            "-silent"
        ],
        capture_output=True,
        text=True
    )

    endpoints = list(set(result.stdout.splitlines()))

    return endpoints


def save_endpoints(endpoints):

    with open("output/endpoints.txt", "w") as file:

        for endpoint in sorted(endpoints):

            file.write(endpoint + "\n")
