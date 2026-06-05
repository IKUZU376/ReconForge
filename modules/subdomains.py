import subprocess


def run_subfinder(domain):

    print(f"[+] Running Subfinder on {domain}")

    result = subprocess.run(
        ["subfinder", "-d", domain, "-silent"],
        capture_output=True,
        text=True
    )

    subdomains = result.stdout.splitlines()

    return list(set(subdomains))


def save_subdomains(subdomains):

    with open("output/subdomains.txt", "w") as file:

        for sub in subdomains:
            file.write(sub + "\n")
