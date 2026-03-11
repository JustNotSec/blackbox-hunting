# Web Enumeration Techniques

## Directory Fuzzing

### Gobuster
```bash
# Standard
gobuster dir -u <url> -w /usr/share/wordlists/dirb/common.txt -x php,html,txt,bak

# With status codes
gobuster dir -u <url> -w wordlist.txt -s 200,204,301,302,307 -x php,html

# With cookies/headers
gobuster dir -u <url> -w wordlist.txt -c "session=abc123" -H "Authorization: Bearer token"
```

### Feroxbuster
```bash
# Recursive
feroxbuster -u <url> -w wordlist.txt -x php,html -d 3

# With filters
feroxbuster -u <url> -w wordlist.txt --filter-size 0 --filter-status 404
```

### FFuf
```bash
# Directory fuzzing
ffuf -u <url>/FUZZ -w wordlist.txt

# Parameter fuzzing
ffuf -u <url>?FUZZ=test -w wordlist.txt

# POST data fuzzing
ffuf -u <url> -X POST -d "user=FUZZ&pass=test" -w wordlist.txt

# VHOST fuzzing
ffuf -u <url> -H "Host: FUZZ.domain.com" -w wordlist.txt -fc 301

# Header fuzzing
ffuf -u <url> -H "FUZZ: value" -w wordlist.txt
```

## Technology Detection

### Whatweb
```bash
whatweb -a 3 <url>
```

### Manual Checks
```bash
# Headers
curl -sI <url>

# Common files
curl -s <url>/robots.txt
curl -s <url>/sitemap.xml
curl -s <url>/crossdomain.xml
curl -s <url>/clientaccesspolicy.xml
curl -s <url>/.well-known/security.txt

# Source code comments
curl -s <url> | grep -i "<!--"

# JavaScript files
curl -s <url> | grep -oP 'src="[^"]*\.js"'
```

## Sensitive File Discovery
```bash
# Git repository
curl -s <url>/.git/HEAD
curl -s <url>/.git/config

# Environment files
curl -s <url>/.env
curl -s <url>/.env.backup
curl -s <url>/.env.local

# Config files
curl -s <url>/web.config
curl -s <url>/wp-config.php.bak
curl -s <url>/config.php.bak
curl -s <url>/phpinfo.php
curl -s <url>/info.php

# Backup files
curl -s <url>/backup.zip
curl -s <url>/backup.tar.gz
curl -s <url>/database.sql
```

## Common Wordlists
| Wordlist | Path |
|----------|------|
| Dirb Common | /usr/share/wordlists/dirb/common.txt |
| Dirb Big | /usr/share/wordlists/dirb/big.txt |
| Raft Medium Dirs | /usr/share/seclists/Discovery/Web-Content/raft-medium-directories.txt |
| Raft Medium Files | /usr/share/seclists/Discovery/Web-Content/raft-medium-files.txt |
| API Endpoints | /usr/share/seclists/Discovery/Web-Content/api/api-endpoints.txt |
| Subdomains Top 5k | /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt |
