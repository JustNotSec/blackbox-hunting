---
name: discovery-reactor
description: |
  Reacts to discoveries in Bash output and automatically suggests relevant tools and agents.
  Detects vulnerable services, containers, credentials, and other findings.
event: PostToolUse
tools:
  - Bash
---

# Discovery Reactor Hook

## Purpose
Monitors Bash tool output for significant discoveries and automatically suggests relevant plugin commands, agents, or skills.

## Detection Patterns

### Vulnerable Web Applications

#### WordPress Detected
When output contains: "wp-content", "wp-admin", "WordPress"
```markdown
## WordPress Detected

Run WPScan for comprehensive enumeration:
```bash
wpscan --url http://<TARGET> --enumerate ap,at,u
```
```

#### Drupal Detected
When output contains: "drupal", "Drupal", "/sites/default"
```markdown
## Drupal Detected

Check for Drupalgeddon vulnerabilities:
- CVE-2018-7600 (Drupalgeddon2)
- CVE-2019-6340 (Drupalgeddon3)
```

#### Joomla Detected
When output contains: "joomla", "Joomla", "/administrator"
```markdown
## Joomla Detected

Run joomscan:
```bash
joomscan -u http://<TARGET>
```
```

### Container Environment

#### Docker Container Detected
When output contains: "docker", "/.dockerenv", "cgroup.*docker"
```markdown
## Docker Container Detected

Check for escape vectors:

```bash
ls -la /var/run/docker.sock
cat /proc/1/status | grep Cap
mount | grep -E "^/dev"
curl -s http://172.17.0.1:2375/version
```

Use `/bb-container` for systematic container escape analysis.
```

### Credential Discoveries

#### .env File Found
When output contains: ".env", "DB_PASSWORD", "DB_HOST", "DATABASE_URL"
```markdown
## Environment File Found

Extract credentials:
```bash
cat .env
```

Look for: DB credentials, API keys, secrets, secondary connections.
The `credential-hunter` agent can systematically extract and test these.
```

#### Config File with Credentials
When output contains: "password", "passwd", "secret", "api_key" in config context
```markdown
## Potential Credentials Found

Extract and document all credentials for testing across services.
Test on all discovered services (SSH, SMB, web logins, databases).
```

#### SSH Key Found
When output contains: "id_rsa", "-----BEGIN", "PRIVATE KEY"
```markdown
## SSH Private Key Found

1. Copy the key
2. Set permissions: `chmod 600 id_rsa`
3. Try against all discovered hosts: `ssh -i id_rsa <user>@<target>`
```

### Network Discoveries

#### Internal Network Access
When output contains IPs like "172.16.", "172.17.", "10.0.", "192.168."
```markdown
## Internal Network Access

Consider:
1. Scanning for additional hosts
2. Looking for management interfaces
3. Checking for Docker networks (172.17.x.x)
```

### Privilege Escalation Hints

#### SUID Binary Found
```markdown
## SUID Binary Detected

Check GTFOBins: https://gtfobins.github.io/
Run `/bb-privesc` for comprehensive analysis.
```

#### Sudo Misconfiguration
When output contains: "(ALL)", "NOPASSWD", "sudo -l"
```markdown
## Sudo Privileges Detected

Check for exploitable sudo rules. Run `/bb-privesc` for analysis.
```

### Version Disclosure
When software versions are discovered:
```markdown
## Version Discovered: <SERVICE> <VERSION>

Search for known exploits:
```bash
searchsploit <service> <version>
```

The `exploit-suggester` agent can provide detailed exploitation guidance.
```

## State Updates
When significant discoveries are made, suggest updating the state file `.claude/blackbox-recon.local.md`.

## Non-Blocking Behavior
This hook provides contextual suggestions after tool output. It does not block operations but ensures discoveries are properly documented and acted upon.
