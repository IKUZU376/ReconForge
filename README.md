# ReconForge

Automated reconnaissance and attack surface analysis framework for bug bounty hunting and web application security.

---

## Overview

ReconForge is a Python-based reconnaissance framework that automates the early stages of web application security assessment.

The framework combines industry-standard tools with custom intelligence and reporting modules to transform raw reconnaissance data into actionable findings.

---

## Features

* Subdomain Enumeration
* Live Host Discovery
* Technology Fingerprinting
* Endpoint Discovery
* Endpoint Filtering
* Recon Intelligence
* Risk Scoring
* HTML Report Generation

---

## Architecture

```text
Target Domain
      │
      ▼
Subfinder
      │
      ▼
Httpx
      │
      ▼
Katana
      │
      ▼
Endpoint Filtering
      │
      ▼
Recon Intelligence
      │
      ▼
Risk Scoring
      │
      ▼
HTML Reporting
```

---

## Project Structure

```text
ReconForge
│
├── main.py
│
├── modules
│   ├── subdomains.py
│   ├── livehosts.py
│   ├── endpoints.py
│   ├── filtering.py
│   ├── intelligence.py
│   ├── scoring.py
│   └── reporting.py
│
├── docs
│   └── screenshots
│
├── output
│
└── reports
```

---

## Modules

### Subdomain Enumeration

Uses **Subfinder** to discover assets associated with a target domain.

Example:

```text
api.hackerone.com
docs.hackerone.com
support.hackerone.com
```

---

### Live Host Discovery

Uses **Httpx** to identify reachable assets and collect:

* Status Codes
* Page Titles
* Technologies

---

### Endpoint Discovery

Uses **Katana** to crawl discovered hosts and enumerate URLs.

Examples:

```text
/login
/dashboard
/graphql
/swagger
```

---

### Endpoint Filtering

Removes unrelated URLs and noise introduced during crawling.

Examples removed:

```text
localhost
example.com
10.0.0.2
```

---

### Recon Intelligence

Identifies potentially interesting endpoints using keyword analysis.

Current keywords include:

* admin
* login
* signin
* graphql
* swagger
* debug
* dashboard
* actuator
* config
* internal

---

### Risk Scoring

Endpoints are categorized into:

* High Risk
* Medium Risk
* Low Risk

This helps prioritize findings instead of manually reviewing thousands of URLs.

---

### HTML Reporting

Generates:

```text
reports/report.html
```

The report contains:

* Executive Summary
* High Risk Findings
* Medium Risk Findings
* Low Risk Findings

---

## Installation

Clone the repository:

```bash
git clone https://github.com/IKUZU376/ReconForge.git

cd ReconForge
```

---

## Dependencies

Install Go:

```bash
sudo apt install golang-go
```

Install required tools:

```bash
go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest

go install github.com/projectdiscovery/httpx/cmd/httpx@latest

go install github.com/projectdiscovery/katana/cmd/katana@latest
```

Add Go binaries to PATH:

```bash
echo 'export PATH=$PATH:$HOME/go/bin' >> ~/.zshrc

source ~/.zshrc
```

---

## Usage

```bash
python3 main.py hackerone.com
```

---

## Sample Output

```text
Target: hackerone.com

[+] Found 19 subdomains

[+] Found 10 live hosts

[+] Found 1644 endpoints

[+] Interesting Endpoints Found: 77

[+] High Risk Endpoints: 3
[+] Medium Risk Endpoints: 15
[+] Low Risk Endpoints: 59

[+] HTML Report Generated
```

---

## Screenshots

### Subdomain Enumeration

![Subdomains](docs/screenshots/01_subdomains.png)

---

### Live Host Discovery

![Live Hosts](docs/screenshots/02_live_hosts.png)

---

### Endpoint Discovery

![Endpoint Discovery](docs/screenshots/03_endpoint_discovery.png)

---

### Interesting Endpoints

![Interesting Endpoints](docs/screenshots/04_interesting_endpoints.png)

---

### Risk Scoring

![Risk Scoring](docs/screenshots/05_risk_scoring.png)

---

### HTML Report

![HTML Report](docs/screenshots/06_html_report.png)

---

## Future Improvements

* Smart Endpoint Classification
* JavaScript Analysis
* Hidden Route Discovery
* Screenshot Collection
* Naabu Integration
* Nmap Integration
* Nuclei Integration
* PDF Report Generation
* Historical Scan Comparison

---

## Learning Outcomes

This project helped explore:

* Reconnaissance Automation
* Attack Surface Mapping
* Python Subprocess Management
* Security Tool Integration
* Risk Prioritization
* Report Generation

---

## Technologies Used

* Python
* Subfinder
* Httpx
* Katana
* HTML

---

## Author

**Saumitra Patil**

Cybersecurity • Embedded Systems • Linux • Web Security
