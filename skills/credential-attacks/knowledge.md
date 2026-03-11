# Credential Attacks

## Password Cracking

### Hash Identification
```bash
hashid '<hash>'
hash-identifier
```

### Hashcat
```bash
# Dictionary
hashcat -m <mode> hash.txt wordlist.txt

# With rules
hashcat -m <mode> hash.txt wordlist.txt -r best64.rule

# Brute force
hashcat -m <mode> hash.txt -a 3 ?a?a?a?a?a?a

# Show cracked
hashcat -m <mode> hash.txt --show
```

### John the Ripper
```bash
# Auto-detect + crack
john hash.txt --wordlist=rockyou.txt

# Specific format
john --format=raw-md5 hash.txt --wordlist=rockyou.txt

# Show
john --show hash.txt
```

### Common Hashcat Modes
| Mode | Type |
|------|------|
| 0 | MD5 |
| 100 | SHA1 |
| 1400 | SHA256 |
| 1800 | SHA512 Unix |
| 500 | MD5 Crypt |
| 1000 | NTLM |
| 3200 | bcrypt |
| 5600 | NTLMv2 |
| 13100 | Kerberoast |
| 18200 | AS-REP |

## Online Brute Force

### Hydra
```bash
# SSH
hydra -L users.txt -P passwords.txt ssh://<target> -t 4

# FTP
hydra -L users.txt -P passwords.txt ftp://<target>

# HTTP POST
hydra -L users.txt -P passwords.txt <target> http-post-form "/login:user=^USER^&pass=^PASS^:F=Invalid"

# HTTP Basic Auth
hydra -L users.txt -P passwords.txt <target> http-get /admin

# SMB
hydra -L users.txt -P passwords.txt smb://<target>

# RDP
hydra -L users.txt -P passwords.txt rdp://<target> -t 1
```

### CrackMapExec
```bash
# SMB password spray
crackmapexec smb <target> -u users.txt -p passwords.txt --continue-on-success

# Username = password
crackmapexec smb <target> -u users.txt -p users.txt --no-bruteforce
```

## Password Wordlists
| Wordlist | Purpose |
|----------|---------|
| rockyou.txt | General purpose |
| /usr/share/seclists/Passwords/Common-Credentials/ | Common passwords |
| /usr/share/seclists/Passwords/Default-Credentials/ | Default creds |
| Custom (cewl) | Target-specific |

### CeWL (Custom Wordlist)
```bash
cewl http://<target> -d 2 -m 5 -w custom_wordlist.txt
```
