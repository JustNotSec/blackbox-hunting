---
name: bb-vulnscan
description: |
  Automated vulnerability scanning and CVE analysis.
  Runs nuclei, searchsploit, and nmap vuln scripts to identify known vulnerabilities.
  Use after /bb-recon and /bb-enum when services and versions are identified.
argument-hint: "<target> [--deep] [--cve-only]"
allowed-tools:
  - Bash
  - Read
  - Write
  - WebFetch
  - WebSearch
  - Glob
  - Grep
  - TodoWrite
---

# Vulnerability Scanning

## Overview
Performs automated vulnerability scanning using multiple tools and techniques to identify known CVEs, misconfigurations, and security weaknesses.

## Phase 1: Nuclei Scanning

### Basic Scan
```bash
mkdir -p vulnscan
nuclei -u http://<TARGET> -o vulnscan/nuclei_basic.txt
```

### Targeted Templates
```bash
# CVE-specific
nuclei -u http://<TARGET> -t cves/ -o vulnscan/nuclei_cves.txt

# Misconfigurations
nuclei -u http://<TARGET> -t misconfiguration/ -o vulnscan/nuclei_misconfig.txt

# Exposures
nuclei -u http://<TARGET> -t exposures/ -o vulnscan/nuclei_exposures.txt

# Default logins
nuclei -u http://<TARGET> -t default-logins/ -o vulnscan/nuclei_defaults.txt

# Technologies
nuclei -u http://<TARGET> -t technologies/ -o vulnscan/nuclei_tech.txt
```

### Bulk Subdomain Scan
```bash
# Scan all subdomains
nuclei -l recon/all_subdomains.txt -o vulnscan/nuclei_subs.txt
```

## Phase 2: Nmap Vulnerability Scripts

```bash
# General vulnerability scan
nmap --script vuln -p<OPEN_PORTS> -oN vulnscan/nmap_vuln.txt <TARGET>

# HTTP-specific
nmap --script http-vuln* -p80,443,8080 <TARGET>

# SMB-specific
nmap --script smb-vuln* -p445 <TARGET>

# SSL vulnerabilities
nmap --script ssl-heartbleed,ssl-poodle,ssl-ccs-injection -p443 <TARGET>
```

## Phase 3: Searchsploit

```bash
# Search by service and version
searchsploit <service> <version>

# Search and copy exploit
searchsploit -m <exploit_id>

# JSON output
searchsploit --json <service> <version>
```

## Phase 4: Manual CVE Analysis

For each discovered service version:
1. Search NVD/CVE databases
2. Check for public PoCs on GitHub
3. Cross-reference with Exploit-DB
4. Check vendor security advisories

## Output Format

```markdown
# Vulnerability Scan Results: <TARGET>

## Critical Findings
| CVE/Vuln | Service | Severity | Exploitable | PoC Available |
|----------|---------|----------|-------------|---------------|

## High Findings
| CVE/Vuln | Service | Severity | Exploitable | PoC Available |
|----------|---------|----------|-------------|---------------|

## Medium Findings
| CVE/Vuln | Service | Severity | Notes |
|----------|---------|----------|-------|

## Low / Informational
| Finding | Service | Notes |
|---------|---------|-------|

## Exploitation Recommendations
1. [Most promising vector]
2. [Alternative approaches]

## Mitigations Recommended
- [For each finding]
```

## Error Handling
- If nuclei templates outdated, run `nuclei -ut` to update
- If scan too slow, reduce template scope
- If target blocks scans, increase delay between requests
