---
name: bb-crack
description: |
  Hash identification and cracking workflows.
  Identifies hash types and runs appropriate cracking techniques.
argument-hint: "<hash-or-file> [--wordlist <path>] [--rules]"
allowed-tools:
  - Bash
  - Write
  - Read
---

# Hash Cracking

## Overview
Identifies hash types and runs appropriate cracking techniques using hashcat, john, or online resources.

## Hash Identification
```bash
# Using hashid
hashid '<HASH>'

# Using hash-identifier
hash-identifier

# Using john
john --list=formats | grep -i <type>
```

## Common Hash Types

| Hash Pattern | Type | Hashcat Mode |
|-------------|------|--------------|
| 32 hex chars | MD5 | 0 |
| 40 hex chars | SHA1 | 100 |
| 64 hex chars | SHA256 | 1400 |
| 128 hex chars | SHA512 | 1800 |
| $1$ | MD5 Crypt | 500 |
| $2a$/$2b$ | bcrypt | 3200 |
| $5$ | SHA256 Crypt | 7400 |
| $6$ | SHA512 Crypt | 1800 |
| $apr1$ | Apache MD5 | 1600 |
| NTHash (32 hex) | NTLM | 1000 |
| $krb5tgs$ | Kerberoast | 13100 |
| $krb5asrep$ | AS-REP | 18200 |

## Cracking Commands

### Hashcat
```bash
# Dictionary attack
hashcat -m <MODE> hash.txt /usr/share/wordlists/rockyou.txt

# With rules
hashcat -m <MODE> hash.txt /usr/share/wordlists/rockyou.txt -r /usr/share/hashcat/rules/best64.rule

# Show cracked
hashcat -m <MODE> hash.txt --show
```

### John the Ripper
```bash
# Auto-detect
john hash.txt --wordlist=/usr/share/wordlists/rockyou.txt

# Specific format
john --format=<FORMAT> hash.txt --wordlist=/usr/share/wordlists/rockyou.txt

# Show cracked
john --show hash.txt
```

## Output
Save cracked credentials and update state file.
