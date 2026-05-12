<div align="center">

![Penetration Testing Portfolio](docs/assets/linkedin-banner.png)

# 🎯 Penetration Testing Portfolio

### Professional ethical-hacking engagements — full kill chain, CVE-mapped, client-ready reports

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Engagements](https://img.shields.io/badge/Engagements-2-blue.svg)]()
[![Findings](https://img.shields.io/badge/Findings-13-red.svg)]()
[![Critical](https://img.shields.io/badge/Critical-6-orange.svg)]()
[![Methodology](https://img.shields.io/badge/Methodology-PTES_·_OWASP-success.svg)]()

</div>

---

## 🎯 About This Portfolio

This repository documents **two full penetration-testing engagements** I performed
as part of the **Hacking Ético (Ethical Hacking)** certification programme at
**MasterD**. Each target was a deliberately vulnerable lab virtual machine; both
were fully compromised to **root** access.

Each engagement includes:

- 📄 **Technical report** — full methodology, command output, screenshots, CVE/CWE mapping, exploitation walk-through (Spanish, ~40+ pages)
- 📊 **Executive report** — business-impact summary, risk ratings, prioritised remediation (Spanish, ~10 pages)
- 📝 **English summary** — concise English walk-through for international reviewers

The goal: demonstrate the full pentesting workflow — **reconnaissance, enumeration, exploitation, lateral movement, privilege escalation, and professional reporting** — exactly as it would be delivered to a real client.

---

## 🗺️ Methodology

![Kill Chain](docs/assets/kill-chain.svg)

Every engagement followed the same six-phase methodology:

| Phase | What I did | Tools |
|---|---|---|
| **1 · Recon** | Network discovery, host enumeration | `arp-scan`, `netdiscover` |
| **2 · Enum** | Port + service scanning, application fingerprinting | `nmap`, `WPScan`, `WhatWeb` |
| **3 · Exploit** | RCE, SQL injection, credential cracking, payload delivery | `Metasploit`, `Netcat`, custom payloads |
| **4 · Pivot** | Lateral movement via reused credentials | `SSH`, manual enumeration |
| **5 · Priv Esc** | Linux privilege-escalation via misconfigured `sudo` | `sudo -l`, manual review |
| **6 · Report** | Executive summary + technical report with CVE/CWE refs | `Markdown`, structured templates |

Aligned with **PTES** (Penetration Testing Execution Standard), **OWASP Testing Guide**, and **MITRE ATT&CK** patterns.

---

## 📊 Findings at a Glance

![Severity Breakdown](docs/assets/severity-breakdown.svg)

**13 vulnerabilities** identified across two engagements:

- 🔴 **6 Critical** — Remote Code Execution, authentication bypass, backdoored services
- 🟠 **5 High** — Weak/reused credentials, SQL injection, privilege escalation
- 🟡 **2 Medium** — Brute-force exposure, missing IP restrictions
- ✅ **0 Low / Informational**

**Risk rating:** Both systems were classified as **CRITICAL** — full root compromise achieved on each.

---

## 📁 The Engagements

### 🎯 Engagement 1 — Linux-MD (Debian + WordPress)

> **Target:** `192.168.1.141 / 192.168.1.139` (Debian Linux VM hosting WordPress)
> **Outcome:** Full root access via 5-step exploitation chain
> **Findings:** 7 vulnerabilities (3 Critical · 2 High · 2 Medium)

**Attack chain:**
1. **Anonymous FTP login** → downloaded `wp-config.php` containing DB credentials
2. **phpMyAdmin login** with leaked DB creds → extracted admin password hash
3. **MD5 hash crack** → recovered cleartext WordPress admin password
4. **Theme Editor RCE** → injected PHP reverse shell into `404.php`
5. **SSH login with reused credentials** + `sudo su` → **root**

📖 **[Read the engagement summary](docs/reports/01-debian-wordpress/README.md)**
📄 **Technical report (ES):** `docs/reports/01-debian-wordpress/technical-report-ES.pdf`
📊 **Executive report (ES):** `docs/reports/01-debian-wordpress/executive-report-ES.pdf`

---

### 🎯 Engagement 2 — Aquacero (Ubuntu)

> **Target:** `192.168.1.147` (Ubuntu 20.04 LTS — public-facing service stack)
> **Outcome:** Multiple independent RCE paths → root access
> **Findings:** 6 vulnerabilities (3 Critical · 3 High)

**Three independent exploitation paths:**
1. **Drupalgeddon (CVE-2014-3704)** → Meterpreter session as `www-data`
2. **ProFTPD ModCopy (CVE-2015-3306)** → uploaded PHP shell → RCE
3. **UnrealIRCd backdoor (CVE-2010-2075)** → shell as `boba_fett`

**Plus a fourth attack chain via the web app:**
4. **SQL injection** in payroll application → dumped 16 credentials → SSH access → `sudo su` → **root**

📖 **[Read the engagement summary](docs/reports/02-aquacero-ubuntu/README.md)**
📄 **Technical report (ES):** `docs/reports/02-aquacero-ubuntu/technical-report-ES.pdf`
📊 **Executive report (ES):** `docs/reports/02-aquacero-ubuntu/executive-report-ES.pdf`

---

## 📸 Featured Evidence

A small sample of the 24 screenshots inside the engagement folders — the full attack chains, with every step photographed, live in the individual engagement READMEs.

### Engagement 1 — WordPress to root

| Initial recon | RCE via Theme Editor | Reverse shell caught |
|:---:|:---:|:---:|
| ![Nmap](docs/reports/01-debian-wordpress/screenshots/02-nmap-service-enumeration.png) | ![Theme Editor RCE](docs/reports/01-debian-wordpress/screenshots/09-theme-editor-reverse-shell.png) | ![Reverse shell](docs/reports/01-debian-wordpress/screenshots/10-netcat-reverse-shell-www-data.png) |
| *Service enumeration with `nmap -sV`* | *Theme Editor with PHP reverse-shell payload* | *Netcat catching shell as `www-data`* |

| Database credentials leaked | SSH + sudo → root |
|:---:|:---:|
| ![wp-config.php](docs/reports/01-debian-wordpress/screenshots/04-wp-config-database-credentials.png) | ![Root access](docs/reports/01-debian-wordpress/screenshots/14-ssh-sudo-root-access.png) |
| *`wp-config.php` exposed via anonymous FTP* | *`sudo su` → `whoami → root` → flag captured* |

### Engagement 2 — Three RCE paths + SQLi

| Drupalgeddon RCE | UnrealIRCd backdoor | SQLi credential dump |
|:---:|:---:|:---:|
| ![Drupalgeddon](docs/reports/02-aquacero-ubuntu/screenshots/03-drupalgeddon-meterpreter-rce.png) | ![UnrealIRCd](docs/reports/02-aquacero-ubuntu/screenshots/07-unrealircd-backdoor-rce.png) | ![SQLi dump](docs/reports/02-aquacero-ubuntu/screenshots/08-sqli-union-credential-dump.png) |
| *Meterpreter session as `www-data`* | *Shell as `boba_fett`* | *UNION SQLi dumping all 16 cleartext passwords* |

| ProFTPD ModCopy → shell | SSH chain → root via misconfigured sudo |
|:---:|:---:|
| ![ProFTPD](docs/reports/02-aquacero-ubuntu/screenshots/05-proftpd-modcopy-rce.png) | ![Root via sudo](docs/reports/02-aquacero-ubuntu/screenshots/10-ssh-leia-sudo-root.png) |
| *PHP shell uploaded via `mod_copy`* | *`leia_organa` → `sudo su` → root* |

> 💡 Each engagement README ([Engagement 1](docs/reports/01-debian-wordpress/README.md) · [Engagement 2](docs/reports/02-aquacero-ubuntu/README.md)) contains the full 14 + 10 screenshots embedded at the exact step of the attack chain where they were captured.

---

## 🛠️ Tools & Techniques

| Category | Tools |
|---|---|
| **Network discovery** | `arp-scan`, `netdiscover` |
| **Port / service scanning** | `nmap` (`-sV`, `-Pn`, version detection) |
| **Web enumeration** | `WPScan`, `WhatWeb`, manual directory browsing |
| **Exploitation framework** | `Metasploit` (Drupalgeddon2, ModCopy, UnrealIRCd backdoor modules) |
| **Manual exploitation** | PHP reverse shells, `Netcat` listeners, SQL injection payloads |
| **Authentication attacks** | `WPScan` brute-force with `rockyou.txt`, online MD5 cracking |
| **Post-exploitation** | Linux enumeration (`whoami`, `id`, `sudo -l`, `find`, `cat`) |
| **Documentation** | Markdown reports, screenshot evidence, CVE/CWE mapping |

📖 **[Full methodology doc](methodology/README.md)**

---

## 🎓 Industry Alignment

Every finding in this portfolio is mapped to recognised industry standards:

- 🛡️ **OWASP** — Top 10 Web · Testing Guide · ASVS
- 🎯 **MITRE ATT&CK** — Initial Access (T1190), Credential Access (T1110), Lateral Movement (T1021), Privilege Escalation (T1548)
- 📋 **CWE** — CWE-89 (SQLi), CWE-94 (Code Injection), CWE-306 (Missing Auth), CWE-328 (Weak Hash), CWE-434 (File Upload), CWE-521 (Weak Passwords), CWE-798 (Hardcoded Creds), CWE-912 (Hidden Functionality / Backdoor)
- 📚 **CVE** — CVE-2010-2075, CVE-2014-3704, CVE-2015-3306, CVE-2017-1000117, CVE-2018-0296, CVE-2018-10933, CVE-2019-11510, CVE-2021-37415, CVE-2021-41773, CVE-2022-22965

---

## ⚖️ Ethical & Legal Notice

> 🚨 **All targets in this portfolio are intentionally vulnerable lab virtual machines provided by MasterD as part of the Hacking Ético certification programme.**
>
> No real systems, third-party infrastructure, or production environments were ever tested. All IP addresses (`192.168.1.x`) are private RFC-1918 lab addresses. All "credentials" shown (e.g. `kittykat1`, `help_me_obiwan`) are stock CTF lab credentials with no real-world validity.
>
> **Unauthorised penetration testing is illegal** under the Spanish *Código Penal Art. 197 ter / 264*, the EU NIS2 Directive, the UK Computer Misuse Act, the US CFAA, and equivalent legislation worldwide. **Do not apply these techniques to any system you do not own or have explicit written authorisation to test.**

I follow **responsible disclosure** practices in all real-world security research.

---

## 💼 About Me — Hiring AI / Cybersecurity?

I'm **Preeti Deepak Soni**, a cybersecurity professional based in **Málaga, Spain**, actively looking for roles across Europe in:

- 🎯 **Penetration Testing / Red Team** — adversarial assessment of web, network, and AI systems
- 🛡️ **Security Engineering** — building defences for production systems
- 🚨 **SOC Analysis / Incident Response** — detection, forensics, IR playbooks
- 🔬 **AI Security** — LLM red-teaming, prompt-injection defence, AI safety

This portfolio shows my **traditional pentesting** skills. For my **AI security** work, see the companion repo:

🔗 **[github.com/preetideepaksoni/AI-Security-Simulator](https://github.com/preetideepaksoni/AI-Security-Simulator)** — ASTRA: open-source AI Security Simulator (18-page Streamlit GUI, 13 prompt-injection attacks, 6-layer defence stack, 5-level CTF, aligned with OWASP LLM Top 10 / MITRE ATLAS / NIST AI RMF / EU AI Act)

**Together, the two repos demonstrate the full security stack — offensive + defensive, traditional + AI, technical + client-facing.**

### 📞 Contact

📧 **preetisoni.d@gmail.com**
🔗 **[LinkedIn](https://www.linkedin.com/in/preeti-deepak-soni-6990bb272)**
🐙 **[GitHub](https://github.com/preetideepaksoni)**
📍 Málaga, Spain · open to roles across Europe (remote / hybrid / relocation)

---

## 📜 License

Reports and documentation released under [MIT License](LICENSE) — free for educational use, citation, and adaptation. Please credit the author.

---

<div align="center">

**⭐ If this portfolio is useful, please star the repo.**

*Built with ❤️ as part of a continuous-learning journey in offensive security.*

</div>
