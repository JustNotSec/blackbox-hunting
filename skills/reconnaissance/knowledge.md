# Reconnaissance Techniques

## Port Scanning

### Nmap Scan Types
| Flag | Type | Description |
|------|------|-------------|
| -sS | SYN | Stealthy half-open scan (requires root) |
| -sT | Connect | Full TCP handshake (no root needed) |
| -sU | UDP | UDP port scan |
| -sV | Version | Service version detection |
| -sC | Scripts | Default NSE scripts |
| -O | OS | OS detection |
| -A | Aggressive | OS + Version + Scripts + Traceroute |

### Speed Templates
| -T0 | Paranoid | IDS evasion |
| -T1 | Sneaky | IDS evasion |
| -T2 | Polite | Slow, less bandwidth |
| -T3 | Normal | Default |
| -T4 | Aggressive | Fast, reliable networks |
| -T5 | Insane | Very fast, may miss ports |

### Common Scan Commands
```bash
# Quick recon
nmap -sC -sV -T4 <target>

# Full port scan
nmap -p- -T4 --min-rate=1000 <target>

# UDP top 50
sudo nmap -sU --top-ports 50 <target>

# Vulnerability scan
nmap --script vuln <target>

# Stealth scan
nmap -sS -T2 --scan-delay 1s <target>

# Specific ports detailed
nmap -sC -sV -p 22,80,443,445 <target>
```

### NSE Script Categories
```bash
nmap --script auth <target>       # Authentication related
nmap --script broadcast <target>  # Host discovery
nmap --script default <target>    # Default safe scripts
nmap --script discovery <target>  # Service discovery
nmap --script exploit <target>    # Known exploits
nmap --script external <target>   # External DB queries
nmap --script safe <target>       # Non-intrusive
nmap --script vuln <target>       # Vulnerability detection
```

## Masscan
```bash
# Fast full scan
masscan -p1-65535 <target> --rate=1000 -oL masscan.txt

# Top ports
masscan -p 1-1024 <target> --rate=500
```

## Subdomain Enumeration

### Passive
```bash
# Subfinder
subfinder -d <domain> -all -o subs.txt

# Amass
amass enum -passive -d <domain> -o amass.txt

# crt.sh
curl -s "https://crt.sh/?q=%25.<domain>&output=json" | jq -r '.[].name_value' | sort -u

# Google dorking
# site:example.com -www
# inurl:example.com
```

### Active
```bash
# DNS brute force
gobuster dns -d <domain> -w wordlist.txt

# VHOST fuzzing
ffuf -u http://<target> -H "Host: FUZZ.<domain>" -w wordlist.txt -fc 301,302

# Zone transfer
dig axfr @<ns-server> <domain>
```

## OSINT
```bash
# Whois
whois <domain>

# DNS records
dig ANY <domain>
host -a <domain>

# Reverse DNS
dig -x <ip>

# ASN lookup
whois -h whois.radb.net -- '-i origin <ASN>'
```
