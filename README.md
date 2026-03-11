# blackbox-recon-plugin

Claude Code plugin for black-box reconnaissance and security testing.

> **Note**: This plugin is designed for **authorized security testing only**. Always ensure you have proper authorization before testing any target.

## Features

- **Fully Automated Scanning**: Minimal user input required for reconnaissance and enumeration
- **Multi-Phase Methodology**: Recon → Enum → Vuln Scan → Exploit → Report
- **Subdomain Enumeration**: Passive and active subdomain discovery
- **Web Application Testing**: OWASP Top 10 checks, directory fuzzing, CMS scanning
- **Vulnerability Scanning**: Nuclei, nmap scripts, searchsploit integration
- **Intelligent Suggestions**: Automatic next-step recommendations based on findings
- **Session Persistence**: Resume previous testing sessions with full context
- **Comprehensive Tooling**: Integration with industry-standard tools

## Installation

```bash
# Clone to Claude plugins directory
git clone <repo-url> ~/.claude/plugins/blackbox-recon-plugin

# Or use with --plugin-dir
claude --plugin-dir /path/to/blackbox-recon-plugin
```

### Prerequisites

Required tools (run `/bb-setup` to verify):

**Core:**
- nmap
- gobuster or feroxbuster
- nikto
- subfinder / amass
- nuclei
- curl / wget

**Recommended:**
- searchsploit
- crackmapexec
- hydra
- sqlmap
- ffuf / wfuzz
- wpscan
- sslscan / testssl.sh

## Quick Start

```bash
# Verify environment
/bb-setup

# Start full automated assessment
/blackbox example.com

# Or run individual phases
/bb-recon example.com          # Network recon & subdomain enum
/bb-enum 10.10.10.5            # Service enumeration
/bb-web http://example.com     # Web application testing
/bb-vulnscan example.com       # Vulnerability scanning
/bb-report                     # Generate final report
```

## Commands

| Command | Description |
|---------|-------------|
| `/blackbox <target>` | Full automated recon & testing methodology |
| `/bb-setup` | Verify environment and tool installation |
| `/bb-recon <target>` | Network reconnaissance & subdomain enumeration |
| `/bb-enum <target>` | Service-specific enumeration |
| `/bb-web <url>` | Web application security testing |
| `/bb-vulnscan <target>` | Vulnerability scanning (nuclei, nmap, searchsploit) |
| `/bb-ad <target>` | Active Directory enumeration and attacks |
| `/bb-privesc` | Privilege escalation enumeration |
| `/bb-shell` | Manage reverse shell listeners & payloads |
| `/bb-crack <hash>` | Hash identification & cracking |
| `/bb-spray` | Credential spraying |
| `/bb-container` | Container escape analysis |
| `/bb-report` | Generate assessment report |

## Agents

Autonomous agents triggered contextually:

| Agent | Triggers | Purpose |
|-------|----------|---------|
| network-scanner | "scan", "nmap", "ports" | Automated port & subdomain scanning |
| service-enumerator | "enumerate", "shares", "directories" | Deep service enumeration |
| exploit-suggester | "exploit", "CVE", "vulnerable" | Find and suggest exploits |
| credential-hunter | credentials context | Hunt for credentials and secrets |
| privesc-hunter | "root", "admin", "escalate" | Find privilege escalation vectors |
| shell-manager | "listener", "shell", "reverse shell" | Manage reverse shell sessions |
| source-analyzer | source code discovered | Analyze code for vulnerabilities |
| container-analyzer | container context | Analyze container escape vectors |

## Skills

Knowledge modules available for reference:

- **reconnaissance**: nmap, masscan, subdomain enumeration, OSINT
- **web-enumeration**: gobuster, nikto, ffuf, web fuzzing techniques
- **common-exploits**: SQLi, XSS, LFI, SSRF, RCE, reverse shells
- **linux-privesc**: linpeas, SUID, sudo abuse, kernel exploits
- **windows-privesc**: winpeas, token abuse, service exploitation
- **ad-attacks**: Kerberoasting, AS-REP, LDAP, BloodHound, lateral movement
- **credential-attacks**: hydra, hashcat, password spraying, cracking
- **hash-cracking**: hash identification and cracking workflows
- **source-code-patterns**: identifying vulnerabilities in source code
- **container-escapes**: Docker/LXC/Kubernetes breakout techniques

## Hooks

Automatic behaviors during your session:

| Hook | Event | Purpose |
|------|-------|---------|
| session-init | Session start | Loads previous session state and shows cheatsheet |
| suggest-next-phase | After tool use | Recommends next testing phase based on findings |
| discovery-reactor | After tool use | Reacts to discovered services, credentials, or files |
| pentest-advisor | User prompt | Suggests plugin commands instead of manual tools |

## Workflow

```
┌─────────────────┐
│  1. Setup       │  /bb-setup
│  Verify tools   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  2. Recon       │  /bb-recon
│  Port scanning  │
│  Subdomain enum │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  3. Enumerate   │  /bb-enum, /bb-web
│  Service enum   │
│  Web crawling   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  4. Vuln Scan   │  /bb-vulnscan
│  CVE lookup     │
│  Misconfig      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  5. Exploit     │  exploit-suggester
│  PoC guidance   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  6. Report      │  /bb-report
│  Final report   │
└─────────────────┘
```

## Session Persistence

The plugin maintains state in `.claude/blackbox-recon.local.md`:

- Target information and scope
- Discovered ports, services, and subdomains
- Found credentials and secrets
- Current phase
- Notes and findings

Sessions automatically resume when you start a new Claude Code session.

## Output Structure

```
./
├── recon/
│   ├── nmap_quick.txt
│   ├── nmap_full.txt
│   ├── subdomains.txt
│   └── summary.md
├── enum/
│   ├── gobuster.txt
│   ├── nikto.txt
│   └── summary.md
├── web/
│   ├── technologies.txt
│   └── findings.md
├── vulnscan/
│   ├── nuclei.txt
│   ├── cve_analysis.md
│   └── summary.md
├── exploit/
│   └── analysis.md
└── report/
    └── final_report.md
```

## Tips

1. Always run `/bb-setup` first to ensure tools are available
2. Let scans complete before moving to enumeration
3. Document findings - the plugin maintains notes automatically
4. Try credentials everywhere - reuse is common
5. Check suggestions - plugin recommendations are based on findings
6. Use `/bb-report` at the end to generate a comprehensive report

## Resources

- [HackTricks](https://book.hacktricks.xyz/)
- [PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings)
- [GTFOBins](https://gtfobins.github.io/)
- [LOLBAS](https://lolbas-project.github.io/)
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)

## License

MIT
