---
name: suggest-next-phase
description: |
  Automatically suggests next steps after completing each testing phase.
  Triggers when key findings are identified or phases complete.
event: Stop
---

# Suggest Next Phase Hook

## Purpose
Analyzes current findings and automatically suggests the most logical next steps in the testing methodology.

## Behavior

### After Reconnaissance
When port scan results are available, suggest based on findings:

**If HTTP found (80, 443, 8080)**:
```markdown
## Web Service Detected

Found HTTP on port 80. Recommended next steps:

1. **Run web enumeration**: `/bb-web http://<TARGET>`
2. **Directory fuzzing**: Already included in web enum
3. **Check for known CVEs**: Based on server version

Would you like me to start web enumeration?
```

**If SMB found (445)**:
```markdown
## SMB Service Detected

Found SMB on port 445. Recommended next steps:

1. **Enumerate shares**: `crackmapexec smb <TARGET> --shares`
2. **Check null session**: `smbmap -H <TARGET>`
3. **Run full enum**: `/bb-enum --services smb`
```

**If Kerberos/LDAP found (88, 389)**:
```markdown
## Active Directory Detected

Kerberos/LDAP indicates AD environment. Recommended:

1. **Domain enumeration**: `/bb-ad <TARGET>`
2. **User enumeration**: AS-REP roasting possible
3. **LDAP anonymous bind**: May reveal users
```

### After Enumeration
When credentials or access is discovered:

**Credentials Found**:
```markdown
## Credentials Discovered

Found credentials: `admin:password123`

Recommended actions:
1. **Try on all services**: SSH, SMB, WinRM, Web login
2. **Check for password reuse**
3. **If valid, check privileges**

```bash
crackmapexec smb <TARGET> -u admin -p 'password123'
crackmapexec winrm <TARGET> -u admin -p 'password123'
ssh admin@<TARGET>
```
```

### After Vulnerability Scanning
```markdown
## Vulnerabilities Found

Identified X vulnerabilities. Recommended:

1. **Review critical findings first**
2. **Check for public PoCs**
3. **Use exploit-suggester agent for exploitation guidance**
```

### After Exploitation
When initial shell is obtained:

```markdown
## Shell Obtained!

Initial access achieved. Immediate actions:

1. **Stabilize shell**
2. **Run privilege escalation**: `/bb-privesc`
3. **Hunt for credentials**: credential-hunter agent
4. **Check for sensitive data**
```

### After Full Assessment
```markdown
## Assessment Complete!

All phases completed. Generate final report:

```
/bb-report
```
```

## Phase Detection Logic

Detect current phase by checking:
1. **Recon complete**: `recon/nmap_*.txt` exists
2. **Enum complete**: `enum/summary.md` exists
3. **Vuln scan complete**: `vulnscan/summary.md` exists
4. **Shell obtained**: User mentions "shell", "access"
5. **Root obtained**: User mentions "root", "admin", "system"

## State Update
After each suggestion, update `.claude/blackbox-recon.local.md`.

## Integration
Works with all commands to provide contextual guidance throughout the assessment.
