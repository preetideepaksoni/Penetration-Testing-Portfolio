# 🛠️ Methodology & Tools

This document describes the methodology, tools, and frameworks used across both engagements in this portfolio. The approach is aligned with industry-standard penetration-testing methodologies.

---

## 📐 Methodology

Every engagement follows a six-phase workflow derived from **PTES** (Penetration Testing Execution Standard), the **OWASP Testing Guide**, and **MITRE ATT&CK** patterns:

### Phase 1 — Reconnaissance

**Objective:** Identify live hosts on the target network without alerting defenders.

**Activities:**
- ARP-level host discovery (works behind firewalls that block ICMP)
- MAC-address vendor identification
- Operating-system fingerprinting via TTL / banner heuristics

**Tools:** `arp-scan`, `netdiscover`

---

### Phase 2 — Enumeration

**Objective:** Map the attack surface — every open port, every service version, every exposed endpoint.

**Activities:**
- TCP/UDP port scanning (full-range, then service-version)
- Banner-grabbing for software versions
- Web-application fingerprinting (CMS detection, framework identification)
- Directory enumeration on web services
- CMS-specific deep enumeration (WordPress plugins, themes, users)

**Tools:** `nmap` (`-sV`, `-Pn`, `--script vuln`), `WhatWeb`, `WPScan`, manual browsing

---

### Phase 3 — Exploitation

**Objective:** Gain initial code execution or authenticated access on the target.

**Categories of exploits used in this portfolio:**
- **Known CVEs via Metasploit** — Drupalgeddon2, ProFTPD ModCopy, UnrealIRCd backdoor
- **Misconfigurations** — anonymous FTP, exposed phpMyAdmin, unrestricted admin interfaces
- **Custom payloads** — PHP reverse shells injected into WordPress theme files
- **Authentication attacks** — MD5 hash cracking, SQL injection authentication bypass, brute-force with `WPScan` + `rockyou.txt`
- **Injection attacks** — UNION-based SQL injection for data exfiltration

**Tools:** `Metasploit Framework`, `Netcat`, manual payload crafting, `WPScan`, online hash crackers, `Burp`-style request manipulation

---

### Phase 4 — Pivoting & Lateral Movement

**Objective:** Move from the initial foothold to other systems or accounts.

**Techniques observed in this portfolio:**
- **Credential reuse** — same credentials valid across WordPress admin / SSH / phpMyAdmin
- **Network pivoting** — exploiting multi-interface hosts (`192.168.1.141` → `192.168.1.139`)
- **Service-to-service compromise** — DB credentials in `wp-config.php` → phpMyAdmin → admin password hash → site takeover

**Tools:** `SSH`, manual enumeration, recovered-credential testing

---

### Phase 5 — Privilege Escalation

**Objective:** Move from a low-privilege foothold to administrative / root access.

**Techniques used:**
- **Misconfigured `sudo`** — `sudo su` allowed without proper restriction
- **Service-account compromise** — `www-data` shell elevation via post-exploitation enumeration
- **Group-membership analysis** — identifying Docker-group membership as a potential escalation path

**Tools:** Linux post-exploitation primitives (`id`, `groups`, `sudo -l`, `find / -perm -u=s -type f 2>/dev/null`, `/etc/passwd` analysis, `/etc/shadow` analysis where readable)

---

### Phase 6 — Reporting

**Objective:** Communicate findings to two audiences — technical (engineers who must fix) and executive (decision-makers who must allocate budget).

**Each engagement produced:**
1. **Technical report** (40+ pages, Spanish)
   - Methodology, tools, and rationale
   - Step-by-step exploitation with screenshot evidence
   - Per-finding details: description, severity, CWE, CVE, business impact, technical recommendation
   - Auditor's assessment
2. **Executive report** (~10 pages, Spanish)
   - One-page risk overview
   - Severity-breakdown charts
   - High-level findings table
   - Prioritised remediation roadmap (immediate / short-term / strategic)

**Output formats:** Word / PDF — designed to be deliverable to a real client as-is.

---

## 🔧 Tools Used

| Category | Tool | Purpose |
|---|---|---|
| **Network discovery** | `arp-scan`, `netdiscover` | Layer-2 host discovery |
| **Port / service scanning** | `nmap` | Open ports, service versions, OS detection |
| **Web fingerprinting** | `WhatWeb` | Technology stack identification |
| **CMS enumeration** | `WPScan` | WordPress users, plugins, vulnerabilities, brute-force |
| **Exploitation framework** | `Metasploit` | Drupalgeddon2, ProFTPD ModCopy, UnrealIRCd backdoor modules |
| **Listener / shells** | `Netcat` (`nc -lvnp`) | Reverse-shell catchers |
| **Manual payloads** | Custom PHP, Bash | Theme-editor RCE, SQLi payloads |
| **Authentication attacks** | `WPScan` + `rockyou.txt`, online MD5 crackers | Password recovery |
| **Database interaction** | `phpMyAdmin`, MySQL CLI | Data extraction, hash modification |
| **Transport** | `SSH` | Lateral movement, post-exploitation access |
| **Reporting** | Word / Markdown / PDF | Client deliverables |

---

## 📚 Frameworks & Standards Alignment

Findings and remediation guidance in this portfolio are mapped to:

### OWASP
- **OWASP Top 10 (Web Applications)** — Broken Access Control, Cryptographic Failures, Injection, Identification & Authentication Failures, Vulnerable Components
- **OWASP Testing Guide v4.2** — methodology reference for web-app assessment
- **OWASP ASVS** — verification-level baseline for remediation

### MITRE ATT&CK
- **T1078** — Valid Accounts (credential reuse)
- **T1190** — Exploit Public-Facing Application (Drupal, ProFTPD, UnrealIRCd)
- **T1110** — Brute Force (WPScan against WordPress login)
- **T1505** — Server Software Component (backdoored UnrealIRCd)
- **T1548** — Abuse Elevation Control Mechanism (misconfigured sudo)
- **T1059** — Command and Scripting Interpreter (reverse shells)
- **T1071** — Application Layer Protocol (HTTP exfiltration via PHP shells)

### CWE Taxonomy
- **CWE-89** — SQL Injection
- **CWE-94** — Code Injection
- **CWE-250** — Execution with Unnecessary Privileges
- **CWE-284** — Improper Access Control
- **CWE-306** — Missing Authentication for Critical Function
- **CWE-307** — Improper Restriction of Excessive Authentication Attempts
- **CWE-328** — Use of Weak Hash
- **CWE-434** — Unrestricted Upload of File with Dangerous Type
- **CWE-521** — Weak Password Requirements
- **CWE-798** — Use of Hard-coded Credentials
- **CWE-912** — Hidden Functionality / Backdoor

### Risk Rating
- **CVSS-style severity** — Critical / High / Medium / Low / Informational
- Severity assignment considers **exploitability**, **impact** (CIA triad), and **prerequisites**

---

## 🎯 Why This Methodology

Every step of this six-phase workflow exists because real-world engagements need to:

1. **Be reproducible** — another engineer can replay the same steps and get the same result
2. **Generate evidence** — every claim is backed by screenshot or command output
3. **Map to standards** — clients can ingest the findings into their existing GRC / ticketing systems
4. **Communicate risk** — the executive report is what gets read by the CISO; the technical report is what gets read by the engineering team
5. **Drive remediation** — findings are useless without prioritised, actionable fix guidance

This portfolio demonstrates not just *attacker* skills, but the *complete pentester workflow* — the same workflow you'd use on a real client engagement.

---

## 📖 Further Reading

- **PTES** — http://www.pentest-standard.org/
- **OWASP Testing Guide** — https://owasp.org/www-project-web-security-testing-guide/
- **MITRE ATT&CK** — https://attack.mitre.org/
- **OSCP / OffSec methodology** — *Penetration Testing with Kali Linux (PWK)*
- **NIST SP 800-115** — Technical Guide to Information Security Testing and Assessment
