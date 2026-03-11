---
name: blackbox
description: |
  Full automated black-box reconnaissance and security testing methodology.
  Runs all phases: setup verification, reconnaissance, enumeration, vulnerability scanning, and exploitation guidance.
  Use this command when starting a new target assessment.
argument-hint: "<target> [--scope <domains/IPs>] [--output-dir <path>]"
allowed-tools:
  - Bash
  - Read
  - Write
  - Glob
  - Grep
  - WebFetch
  - WebSearch
  - TodoWrite
---

# Full Black-Box Reconnaissance & Security Testing

## Overview
This command executes a complete automated reconnaissance and black-box testing methodology against a target. It follows the standard phases: Setup → Recon → Enumeration → Vulnerability Scanning → Exploitation Guidance → Reporting.

## Prerequisites
- nmap installed and accessible
- gobuster or feroxbuster for web fuzzing
- nikto for web vulnerability scanning
- subfinder/amass for subdomain enumeration
- nuclei for vulnerability scanning
- curl/wget for HTTP requests
- User has authorization to test the target

## Execution Flow

### Phase 1: Environment Setup
First, verify all required tools are installed:

```bash
# Check core tools
which nmap gobuster nikto subfinder nuclei curl
```

If tools are missing, inform the user and suggest installation commands.

### Phase 2: Initial Reconnaissance
Run comprehensive port scanning and subdomain discovery:

```bash
# Quick scan for common ports
nmap -sC -sV -oN recon/nmap_quick.txt <TARGET>

# Full TCP port scan (run in background)
nmap -p- -T4 --min-rate=1000 -oN recon/nmap_full.txt <TARGET>

# UDP scan for top ports
sudo nmap -sU --top-ports 20 -oN recon/nmap_udp.txt <TARGET>

# Subdomain enumeration (if domain target)
subfinder -d <DOMAIN> -o recon/subdomains.txt
amass enum -passive -d <DOMAIN> -o recon/amass_subs.txt
```

### Phase 3: Service Enumeration
Based on discovered ports and subdomains, run targeted enumeration:

**For HTTP/HTTPS (80, 443, 8080):**
```bash
# Directory fuzzing
gobuster dir -u http://<TARGET> -w /usr/share/wordlists/dirb/common.txt -o enum/gobuster.txt

# Technology fingerprinting
whatweb -a 3 http://<TARGET>

# Vulnerability scan
nikto -h http://<TARGET> -o enum/nikto.txt
```

**For SMB (445):**
```bash
crackmapexec smb <TARGET> --shares
smbclient -L //<TARGET> -N
```

**For DNS (53):**
```bash
dig axfr @<TARGET> <DOMAIN>
```

### Phase 4: Vulnerability Scanning
```bash
# Nuclei scan
nuclei -u http://<TARGET> -t cves/ -o vulnscan/nuclei.txt

# Searchsploit
searchsploit <service_name> <version>
```

### Phase 5: Exploitation Guidance
Based on findings, suggest:
1. Exploit modules (manual or automated)
2. Credential attacks if login forms found
3. File upload vulnerabilities
4. Command injection vectors
5. Known CVEs with PoC

### Phase 6: Reporting
Generate a structured findings report.

## Output Format
Create a structured findings file:

```markdown
# Target Assessment: <TARGET>

## Scope
- Target: <TARGET>
- Date: <DATE>

## Open Ports
| Port | Service | Version |
|------|---------|---------|

## Subdomains Found
- [list]

## Web Findings
- Directories discovered:
- Technologies detected:
- Vulnerabilities found:

## Credentials Found
- Username:
- Password:

## Attack Vectors
1.
2.

## Risk Summary
| Finding | Severity | Status |
|---------|----------|--------|
```

## State File
Save progress to `.claude/blackbox-recon.local.md` for session persistence.

## Error Handling
- If nmap fails, check if running as root for SYN scans
- If wordlists not found, suggest alternatives or download
- If target unreachable, verify network connectivity

## Integration
This command orchestrates the following sub-commands:
- `/bb-recon` for reconnaissance
- `/bb-enum` for service enumeration
- `/bb-web` for web testing
- `/bb-vulnscan` for vulnerability scanning
- `/bb-report` for report generation
