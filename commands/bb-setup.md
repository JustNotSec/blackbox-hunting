---
name: bb-setup
description: |
  Verify security testing environment and tool installation.
  Use this before starting a recon/pentest engagement to ensure all required tools are available.
argument-hint: "[--install-missing] [--check-vpn]"
allowed-tools:
  - Bash
  - Write
  - Read
---

# Environment Setup Verification

## Overview
Verifies that all required reconnaissance and security testing tools are installed and accessible. Optionally installs missing tools.

## Tool Categories

### Core Tools (Required)
```bash
# Network scanning
which nmap masscan

# Web enumeration
which gobuster feroxbuster nikto whatweb

# Credential attacks
which hydra medusa

# SSL/TLS testing
which sslscan testssl.sh

# DNS tools
which dig host dnsrecon dnsenum

# Subdomain enumeration
which subfinder amass

# Utilities
which curl wget nc jq
```

### Optional Tools (Recommended)
```bash
# Exploit search
which searchsploit

# Directory fuzzing alternatives
which ffuf wfuzz

# Vulnerability scanning
which nuclei

# Screenshot tools
which gowitness eyewitness

# Password cracking
which john hashcat

# CMS scanners
which wpscan joomscan droopescan

# Proxy tools
which sqlmap

# Reverse shell helpers
which rlwrap
```

### Python Tools
```bash
pip3 install impacket
pip3 install crackmapexec
pip3 install dirsearch
```

## Wordlist Verification
```bash
# Check common wordlist locations
ls /usr/share/wordlists/rockyou.txt 2>/dev/null
ls /usr/share/wordlists/dirb/common.txt 2>/dev/null
ls /usr/share/seclists/ 2>/dev/null
```

### Download SecLists if Missing
```bash
sudo git clone https://github.com/danielmiessler/SecLists.git /usr/share/seclists
```

## VPN Verification
```bash
# Check VPN connection
ip addr show tun0 2>/dev/null || echo "No VPN connection detected"
```

## Output
Generate a setup report:

```markdown
# Environment Check Results

## Core Tools
| Tool | Status | Version |
|------|--------|---------|
| nmap | ✓ | 7.94 |
| gobuster | ✓ | 3.6 |
...

## Missing Tools
- [List any missing tools with install commands]

## VPN Status
- Connected: Yes/No
- Interface: tun0

## Wordlists Available
- rockyou.txt: Yes/No
- SecLists: Yes/No

## Ready to Start: YES/NO
```

## Error Handling
- If tools missing and --install-missing not set, provide install commands
- If VPN not connected, remind user to connect if needed
- If running as non-root, warn about limitations (SYN scans, etc.)
