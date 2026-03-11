# Hash Cracking Reference

## Hash Identification

### By Length
| Length | Possible Types |
|--------|---------------|
| 32 hex | MD5, NTLM |
| 40 hex | SHA1 |
| 56 hex | SHA224 |
| 64 hex | SHA256 |
| 96 hex | SHA384 |
| 128 hex | SHA512 |

### By Prefix
| Prefix | Type | Hashcat Mode |
|--------|------|-------------|
| $1$ | MD5 Crypt | 500 |
| $2a$/$2b$/$2y$ | bcrypt | 3200 |
| $5$ | SHA256 Crypt | 7400 |
| $6$ | SHA512 Crypt | 1800 |
| $apr1$ | Apache MD5 | 1600 |
| $P$ | phpass (WordPress) | 400 |
| $krb5tgs$ | Kerberoast | 13100 |
| $krb5asrep$ | AS-REP | 18200 |

### Tools
```bash
hashid '<hash>'
hash-identifier
```

## Cracking Workflows

### Standard Dictionary
```bash
hashcat -m <mode> hash.txt /usr/share/wordlists/rockyou.txt
john hash.txt --wordlist=/usr/share/wordlists/rockyou.txt
```

### With Rules
```bash
hashcat -m <mode> hash.txt rockyou.txt -r /usr/share/hashcat/rules/best64.rule
hashcat -m <mode> hash.txt rockyou.txt -r /usr/share/hashcat/rules/rockyou-30000.rule
john hash.txt --wordlist=rockyou.txt --rules=best64
```

### Brute Force
```bash
# 6 char alphanumeric
hashcat -m <mode> hash.txt -a 3 ?a?a?a?a?a?a

# Custom mask
hashcat -m <mode> hash.txt -a 3 ?u?l?l?l?l?d?d?d  # Capital + 4 lower + 3 digits
```

### Combinator
```bash
hashcat -m <mode> hash.txt -a 1 wordlist1.txt wordlist2.txt
```

## Online Resources
- CrackStation: https://crackstation.net/
- Hashes.com: https://hashes.com/en/decrypt/hash
