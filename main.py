#!/usr/bin/env python3
"""
Blackbox Recon Plugin - Setup & Verification Utility

Usage:
    python main.py setup          # Verify tool installation
    python main.py init <target>  # Initialize session state
    python main.py status         # Show current session status
"""

import subprocess
import sys
import os
import json
import shutil
from pathlib import Path
from datetime import datetime


# ── Tool Categories ──────────────────────────────────────────────────────────
CORE_TOOLS = {
    "nmap": "Network scanner (port scanning, service detection)",
    "gobuster": "Directory/DNS brute-force",
    "nikto": "Web vulnerability scanner",
    "subfinder": "Subdomain enumeration",
    "nuclei": "Template-based vulnerability scanner",
    "curl": "HTTP client",
    "wget": "File downloader",
    "jq": "JSON processor",
}

RECOMMENDED_TOOLS = {
    "feroxbuster": "Recursive directory fuzzer",
    "ffuf": "Web fuzzer",
    "searchsploit": "Exploit database search",
    "crackmapexec": "SMB/WinRM/LDAP attack tool",
    "hydra": "Brute-force login cracker",
    "smbclient": "SMB client",
    "smbmap": "SMB share enumerator",
    "enum4linux": "Windows/Samba enumerator",
    "ldapsearch": "LDAP client",
    "dig": "DNS lookup",
    "amass": "Subdomain/ASN discovery",
    "wpscan": "WordPress scanner",
    "sqlmap": "SQL injection tool",
    "sslscan": "SSL/TLS scanner",
    "whatweb": "Web technology fingerprinter",
    "hashcat": "GPU hash cracker",
    "john": "Hash cracker (John the Ripper)",
    "hashid": "Hash type identifier",
    "nc": "Netcat",
}

OUTPUT_DIRS = ["recon", "enum", "web", "vulnscan", "exploit", "report"]

STATE_FILE = ".claude/blackbox-recon.local.md"


def check_tool(name: str) -> bool:
    """Check if a tool is available in PATH."""
    return shutil.which(name) is not None


def setup():
    """Verify all required tools and print status."""
    print("=" * 60)
    print("  Blackbox Recon Plugin - Environment Check")
    print("=" * 60)

    # Core tools
    print("\n[Core Tools]")
    core_missing = []
    for tool, desc in CORE_TOOLS.items():
        found = check_tool(tool)
        status = "OK" if found else "MISSING"
        symbol = "+" if found else "-"
        print(f"  [{symbol}] {tool:20s} {status:8s}  {desc}")
        if not found:
            core_missing.append(tool)

    # Recommended tools
    print("\n[Recommended Tools]")
    rec_missing = []
    for tool, desc in RECOMMENDED_TOOLS.items():
        found = check_tool(tool)
        status = "OK" if found else "MISSING"
        symbol = "+" if found else "-"
        print(f"  [{symbol}] {tool:20s} {status:8s}  {desc}")
        if not found:
            rec_missing.append(tool)

    # Wordlists
    print("\n[Wordlists]")
    wordlist_paths = [
        "/usr/share/wordlists/rockyou.txt",
        "/usr/share/wordlists/dirb/common.txt",
        "/usr/share/seclists/",
    ]
    for wl in wordlist_paths:
        found = os.path.exists(wl)
        symbol = "+" if found else "-"
        status = "FOUND" if found else "NOT FOUND"
        print(f"  [{symbol}] {wl:45s} {status}")

    # Summary
    print("\n" + "=" * 60)
    core_ok = len(CORE_TOOLS) - len(core_missing)
    rec_ok = len(RECOMMENDED_TOOLS) - len(rec_missing)
    print(f"  Core:        {core_ok}/{len(CORE_TOOLS)} installed")
    print(f"  Recommended: {rec_ok}/{len(RECOMMENDED_TOOLS)} installed")

    if core_missing:
        print(f"\n  [!] Missing core tools: {', '.join(core_missing)}")
        print("      Install with your package manager (apt, brew, etc.)")
    else:
        print("\n  [*] All core tools installed. Ready to scan!")

    print("=" * 60)
    return len(core_missing) == 0


def init_session(target: str, scope: str = ""):
    """Initialize a new blackbox recon session."""
    os.makedirs(".claude", exist_ok=True)
    for d in OUTPUT_DIRS:
        os.makedirs(d, exist_ok=True)

    now = datetime.now().isoformat(timespec="seconds")
    scope_str = scope if scope else target

    state = f"""---
target: {target}
scope: [{scope_str}]
started: {now}
current_phase: reconnaissance
---

# Blackbox Session: {target}

## Progress
- [ ] Environment setup verified
- [ ] Initial reconnaissance
- [ ] Full port scan
- [ ] Service enumeration
- [ ] Vulnerability scanning
- [ ] Exploitation analysis
- [ ] Report generation

## Open Ports
_No ports scanned yet._

## Subdomains Found
_None yet._

## Credentials Found
| Username | Password/Hash | Source | Tested On |
|----------|---------------|--------|-----------|

## Users Discovered
_None yet._

## Current Notes
- Session initialized {now}
- Target: {target}

## Next Steps
1. Run `/bb-setup` to verify tools
2. Run `/bb-recon {target}` to start reconnaissance
"""

    with open(STATE_FILE, "w", encoding="utf-8") as f:
        f.write(state)

    print(f"[*] Session initialized for target: {target}")
    print(f"[*] State file: {STATE_FILE}")
    print(f"[*] Output directories created: {', '.join(OUTPUT_DIRS)}")
    print(f"\n[*] Next: run 'claude' and use /bb-recon {target}")


def show_status():
    """Show current session status."""
    if not os.path.exists(STATE_FILE):
        print("[!] No active session. Run: python main.py init <target>")
        return

    with open(STATE_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    print("=" * 60)
    print("  Blackbox Recon - Session Status")
    print("=" * 60)
    print(content)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1].lower()

    if cmd == "setup":
        ok = setup()
        sys.exit(0 if ok else 1)
    elif cmd == "init":
        if len(sys.argv) < 3:
            print("Usage: python main.py init <target> [scope]")
            sys.exit(1)
        target = sys.argv[2]
        scope = sys.argv[3] if len(sys.argv) > 3 else ""
        init_session(target, scope)
    elif cmd == "status":
        show_status()
    else:
        print(f"Unknown command: {cmd}")
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()