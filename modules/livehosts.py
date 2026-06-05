import subprocess


def find_live_hosts():

    print("[+] Running Httpx...")

    result = subprocess.run(
        [
            "httpx",
            "-l",
            "output/subdomains.txt",
            "-status-code",
            "-title",
            "-tech-detect",
            "-silent",
            "-nc"
        ],
        capture_output=True,
        text=True
    )

    return result.stdout.splitlines()


def save_live_hosts(hosts):

    with open("output/live_hosts.txt", "w") as url_file, \
         open("output/live_host_details.txt", "w") as details_file:

        for host in hosts:

            details_file.write(host + "\n")

            url = host.split(" ")[0]

            url_file.write(url + "\n")
