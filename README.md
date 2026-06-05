# ReconForge

Automated reconnaissance and attack surface analysis framework for bug bounty hunting and web application security.

## Features

- Subdomain Enumeration
- Live Host Discovery
- Technology Fingerprinting
- Endpoint Discovery
- Endpoint Filtering
- Recon Intelligence
- Risk Scoring
- HTML Report Generation

## Architecture

Target Domain
↓
Subfinder
↓
Httpx
↓
Katana
↓
Filtering
↓
Recon Intelligence
↓
Risk Scoring
↓
HTML Reporting

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/ReconForge.git

cd ReconForge
```

### Install Dependencies

```bash
go install github.com/projectdiscovery/subfinder/v2/cmd/subfinder@latest

go install github.com/projectdiscovery/httpx/cmd/httpx@latest

go install github.com/projectdiscovery/katana/cmd/katana@latest
```

### Run

```bash
python3 main.py hackerone.com
```

## Project Structure

```text
ReconForge
├── main.py
├── modules
├── output
└── reports
```

## Roadmap

- Smart Endpoint Classification
- JavaScript Analysis
- Screenshot Collection
- Naabu Integration
- Nuclei Integration
- PDF Reporting

## Author

Saumitra Patil
