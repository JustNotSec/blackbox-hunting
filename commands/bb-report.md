---
name: bb-report
description: |
  Generate a comprehensive security assessment report from all findings.
  Aggregates data from recon, enumeration, vulnerability scanning, and exploitation phases.
  Use this at the end of an assessment to produce a final report.
argument-hint: "[--format <md|html>] [--output <path>]"
allowed-tools:
  - Bash
  - Read
  - Write
  - Glob
  - Grep
---

# Security Assessment Report Generator

## Overview
Generates a comprehensive security assessment report by aggregating all findings from the reconnaissance, enumeration, vulnerability scanning, and exploitation phases.

## Data Sources
Read and aggregate from:
- `recon/summary.md` - Port scan and subdomain results
- `enum/summary.md` - Service enumeration findings
- `web/` - Web application testing results
- `vulnscan/` - Vulnerability scan results
- `exploit/analysis.md` - Exploitation analysis
- `.claude/blackbox-recon.local.md` - Session state and credentials

## Report Template

```markdown
# Security Assessment Report

## Executive Summary
- **Target**: <TARGET>
- **Assessment Date**: <DATE>
- **Scope**: <SCOPE>
- **Methodology**: Black-box penetration testing
- **Overall Risk Level**: Critical / High / Medium / Low

### Key Findings Summary
| Severity | Count |
|----------|-------|
| Critical | X |
| High | X |
| Medium | X |
| Low | X |
| Info | X |

## 1. Reconnaissance Results

### 1.1 Network Scanning
| Port | Service | Version | Notes |
|------|---------|---------|-------|

### 1.2 Subdomains Discovered
| Subdomain | IP | Status |
|-----------|----|----|

## 2. Service Enumeration

### 2.1 Web Services
- Technologies detected
- Directories and files discovered
- CMS/Framework information

### 2.2 Other Services
- SMB/FTP/SSH findings
- Database services
- Mail services

## 3. Vulnerability Findings

### 3.1 Critical
| ID | Finding | Service | CVSS | Description | Remediation |
|----|---------|---------|------|-------------|-------------|

### 3.2 High
| ID | Finding | Service | CVSS | Description | Remediation |
|----|---------|---------|------|-------------|-------------|

### 3.3 Medium
| ID | Finding | Service | CVSS | Description | Remediation |
|----|---------|---------|------|-------------|-------------|

### 3.4 Low / Informational
| ID | Finding | Service | Description |
|----|---------|---------|-------------|

## 4. Exploitation Analysis
- Attack vectors identified
- Proof of concept results
- Impact assessment

## 5. Credentials Discovered
| Username | Password/Hash | Source | Services |
|----------|---------------|--------|----------|

## 6. Recommendations
### Immediate Actions (Critical/High)
1. [Action items]

### Short-term Improvements (Medium)
1. [Action items]

### Long-term Improvements (Low)
1. [Action items]

## 7. Tools Used
| Tool | Version | Purpose |
|------|---------|---------|

## Appendix
- Raw scan outputs
- Screenshots
- Additional technical details
```

## Output
Save report to `report/final_report.md`
