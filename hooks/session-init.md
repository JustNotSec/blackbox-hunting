---
name: session-init
description: |
  Initialize blackbox recon session, load previous findings, and set up workspace.
  Runs automatically at the start of each session.
event: SessionStart
---

# Session Initialization Hook

## Purpose
Automatically initializes the security testing environment and restores previous session state when starting a new Claude Code session.

## Behavior

### On Session Start
1. Check for existing state file: `.claude/blackbox-recon.local.md`
2. If state exists, load and display previous progress
3. Verify output directories exist
4. Remind user of current phase and next steps

### State File Structure
The state file `.claude/blackbox-recon.local.md` stores:

```yaml
---
target: 10.10.10.5
domain: example.com
scope: [10.10.10.0/24, *.example.com]
started: 2024-01-15T10:30:00
current_phase: enumeration
---

# Blackbox Session: <TARGET>

## Progress
- [x] Environment setup verified
- [x] Initial reconnaissance complete
- [x] Full port scan complete
- [ ] Service enumeration in progress
- [ ] Vulnerability scanning
- [ ] Exploitation analysis
- [ ] Report generation

## Open Ports
- 22/tcp (ssh) - OpenSSH 8.2
- 80/tcp (http) - Apache 2.4.41
- 443/tcp (https) - nginx 1.18
- 445/tcp (smb) - Samba 4.x

## Subdomains Found
- admin.example.com
- api.example.com
- dev.example.com

## Credentials Found
| Username | Password | Source |
|----------|----------|--------|
| admin | Summer2024! | LDAP description |

## Users Discovered
- administrator
- john.smith
- svc_backup

## Current Notes
- Web app at port 80 has directory listing
- SMB allows null session
- Potential path traversal in /files endpoint

## Next Steps
1. Enumerate SMB shares with null session
2. Test path traversal on web app
3. Try found credentials on SSH
```

### Session Resume Message
When state is found, display:

```markdown
## Resuming Blackbox Session

**Target**: 10.10.10.5
**Current Phase**: Service Enumeration

### Progress Summary
- Reconnaissance: Complete
- Ports found: 22, 80, 443, 445
- Subdomains: 3 found
- Credentials: 1 found

### Recommended Next Action
Continue with service enumeration or run `/bb-enum` for full service enumeration.

Type `/blackbox status` to see full session details.
```

### No Previous Session
When no state exists, display:

```markdown
## Ready for New Blackbox Session

No previous session found. Start a new assessment with:

```
/blackbox <target>
```

Or verify your environment with:

```
/bb-setup
```
```

### Command Cheatsheet
Always display this cheatsheet on session start:

```markdown
## Plugin Command Cheatsheet

| Phase | Command | Purpose |
|-------|---------|---------|
| Setup | `/bb-setup` | Verify tools and environment |
| Setup | `/blackbox <target>` | Full automated assessment |
| Recon | `/bb-recon <target>` | Port scanning & subdomain enum |
| Enum | `/bb-enum <target>` | Service enumeration |
| Enum | `/bb-web <url>` | Web application testing |
| Enum | `/bb-ad <target>` | Active Directory attacks |
| Vuln | `/bb-vulnscan <target>` | Vulnerability scanning |
| Attack | `/bb-crack <hash>` | Hash cracking |
| Attack | `/bb-shell` | Shell management and payloads |
| Attack | `/bb-spray` | Credential spraying |
| Post | `/bb-privesc` | Privilege escalation checks |
| Post | `/bb-container` | Container escape analysis |
| Report | `/bb-report` | Generate assessment report |

**Agents** (triggered automatically or manually):
- `network-scanner` - Comprehensive port/service scanning
- `exploit-suggester` - CVE lookup and exploitation guidance
- `credential-hunter` - Systematic credential discovery
- `source-analyzer` - Code vulnerability analysis
- `container-analyzer` - Docker/LXC escape vectors
```

## Directory Setup
Ensure these directories exist:
```bash
mkdir -p recon enum web vulnscan exploit report
```

## Integration
This hook works with all other commands to maintain persistent state across sessions.
