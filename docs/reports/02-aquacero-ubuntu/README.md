# 🎯 Engagement 2 — Aquacero (Ubuntu)

> **Target:** Ubuntu 20.04 LTS — public-facing multi-service host · `192.168.1.147`
> **Outcome:** Multiple independent RCE paths → root access
> **Risk Rating:** 🔴 **CRITICAL** — three independent unauthenticated RCE vulnerabilities

📄 **Technical report (Spanish, full detail):** `technical-report-ES.pdf`
📊 **Executive report (Spanish, business audience):** `executive-report-ES.pdf`

---

## 📋 Engagement Summary

The Aquacero host exposed a wide attack surface — Drupal CMS, ProFTPD, UnrealIRCd, a custom payroll web app, phpMyAdmin, Samba, CUPS, and MySQL. Three of those services contained **independent, unauthenticated remote code execution vulnerabilities**, each of which alone is sufficient to fully compromise the system. The custom payroll application was also vulnerable to SQL injection, leaking 16 sets of user credentials that enabled SSH access and a fourth root path via misconfigured `sudo`.

This engagement demonstrates the danger of running outdated or backdoored software on internet-facing hosts. **Any one of the four attack chains achieves the same outcome — total root compromise.**

---

## 🗺️ Phase 1 — Reconnaissance

ARP scan identified the target at `192.168.1.147` (Oracle VirtualBox NIC — `08:00:27:61:e5:42`).

![ARP scan identifying target](screenshots/01-arp-scan-target-found.png)

---

## 🔍 Phase 2 — Enumeration

Ran `nmap -sV -Pn 192.168.1.147`. The attack surface was unusually wide — **seven** open services, several running known-vulnerable versions:

| Port | Service | Version | Status |
|---|---|---|---|
| 21 | FTP | `ProFTPD 1.3.5` | 🔴 Vulnerable to ModCopy RCE |
| 22 | SSH | `OpenSSH 8.2p1` | Credential-attack target |
| 80 | HTTP | `Apache 2.4.41` (Drupal + payroll + phpMyAdmin) | 🔴 Multiple paths |
| 445 | SMB | `Samba 4.6.2` | Reconnaissance value |
| 631 | IPP | `CUPS 2.3.1` | Reconnaissance value |
| 3306 | MySQL | (port open, unauth) | Direct DB access risk |
| 6697 | IRC | `UnrealIRCd 3.2.8.1` | 🔴 Backdoored build |

![Nmap full service scan](screenshots/02-nmap-full-service-scan.png)

---

## ⛓️ Attack Chains

### Chain A — Drupalgeddon (CVE-2014-3704)

1. Identified Drupal CMS at `http://192.168.1.147/drupal/`
2. Loaded Metasploit module `exploit/unix/webapp/drupal_drupalgeddon2`
3. Configured payload `php/meterpreter/reverse_tcp` pointing at attacker box
4. Executed — **Meterpreter session opened as `www-data`** in seconds

![Drupalgeddon Meterpreter session](screenshots/03-drupalgeddon-meterpreter-rce.png)

### Chain B — ProFTPD ModCopy (CVE-2015-3306)

1. Identified `ProFTPD 1.3.5` with `mod_copy` enabled on port 21
2. Loaded Metasploit module `exploit/unix/ftp/proftpd_modcopy_exec`
3. Set `SITEPATH=/var/www/html`, `TARGETURI=/`, payload `cmd/unix/reverse_netcat`

![ProFTPD ModCopy module options](screenshots/04-proftpd-modcopy-options.png)

4. Module uploaded a PHP shell via `SITE CPFR` / `SITE CPTO` commands and executed it via HTTP
5. **Shell as `www-data`** — second independent path to the same outcome. The shell had visibility into the application source (Drupal, payroll app, phpMyAdmin).

![ProFTPD ModCopy RCE successful](screenshots/05-proftpd-modcopy-rce.png)

### Chain C — UnrealIRCd Backdoor (CVE-2010-2075)

1. Identified `UnrealIRCd 3.2.8.1` on port 6697 — this specific build's source tarball was backdoored at release
2. Loaded Metasploit module `exploit/unix/irc/unreal_ircd_3281_backdoor`

![UnrealIRCd backdoor module options](screenshots/06-unrealircd-backdoor-options.png)

3. Sent the magic `AB;` command that triggers the backdoor
4. **Shell as `boba_fett`** (member of `users` and `docker` groups — Docker membership = potential additional privilege-escalation path)

![UnrealIRCd backdoor RCE successful](screenshots/07-unrealircd-backdoor-rce.png)

### Chain D — Payroll App SQLi → SSH → root

1. Identified custom payroll app at `/payroll_app.php`
2. **Authentication bypass** with classic SQLi payload: `' OR '1'='1`
3. Once inside, used UNION-based SQLi to dump all 16 user/password pairs:

   ```sql
   ' UNION SELECT username, password, NULL, NULL FROM users#
   ```

4. The application rendered the result directly in its own table, exposing every user/password pair in cleartext:

![SQLi UNION dumping all credentials](screenshots/08-sqli-union-credential-dump.png)

5. SSH'd as `chewbacca` / `rwaaaaawr8` — limited shell, no sudo access. Standard system enumeration confirmed the account had no escalation path.

![SSH chewbacca - limited access](screenshots/09-ssh-chewbacca-limited.png)

6. SSH'd as `leia_organa` / `help_me_obiwan` — this account **had sudo**. Ran `sudo su` → **root**.

![SSH leia_organa + sudo su = root](screenshots/10-ssh-leia-sudo-root.png)

**🏁 Game over.** Full administrative control on the host.

---

## 🔑 Credentials Recovered (via SQLi)

The payroll-app SQLi exposed 16 user/password combinations, **all stored in cleartext** in the database:

| Username | Password (cleartext) |
|---|---|
| `leia_organa` | `help_me_obiwan` |
| `luke_skywalker` | `like_my_father_beforeme` |
| `han_solo` | `nerf_herder` |
| `artoo_detoo` | `b00p_b33p` |
| `chewbacca` | `rwaaaaawr8` |
| `boba_fett` | `mandalorian1` |
| `kylo_ren` | `Daddy_Issues2` |
| `c_three_pio` | `Pr0t0c07` |
| `ben_kenobi` | `thats_no_m00n` |
| `darth_vader` | `Dark_syD3` |
| `anakin_skywalker` | `but_master:(` |
| `jarjar_binks` | `mesah_p@ssw0rd` |
| `lando_calrissian` | `@dm1n1str8r` |
| `jabba_hutt` | `my_kinda_skum` |
| `greedo` | `hanSh0tF1rst` |

The app was not hashing passwords at all — a finding that alone would be CVSS 9+ in any real client engagement.

---

## 🐛 Findings (6 total)

| # | Finding | Severity | CWE | CVE |
|---|---|---|---|---|
| 1 | Drupalgeddon RCE | 🔴 Critical | CWE-94 | CVE-2014-3704 |
| 2 | ProFTPD ModCopy RCE | 🔴 Critical | CWE-434 | CVE-2015-3306 |
| 3 | UnrealIRCd 3.2.8.1 backdoor | 🔴 Critical | CWE-912 | CVE-2010-2075 |
| 4 | Payroll application SQL injection | 🟠 High | CWE-89 | N/A (custom app) |
| 5 | Weak / reused SSH credentials | 🟠 High | CWE-798 | N/A |
| 6 | Privilege escalation via `sudo` misconfig | 🟠 High | CWE-250 | N/A |

**Severity split: 50% Critical, 50% High** — no medium or low findings. Every issue on this host required immediate attention.

---

## 🛡️ Recommendations

**Immediate (within 24 hours):**

1. **Patch or replace Drupal** — upgrade to a supported version with CVE-2014-3704 fix; if EOL, migrate the content.
2. **Replace UnrealIRCd 3.2.8.1** — this specific build is permanently compromised; install a clean build verified by checksum.
3. **Patch ProFTPD** — upgrade past 1.3.5 or disable `mod_copy` if not required.
4. **Disable the payroll app login form pending fixes** — it is currently a public credential dump.

**Short-term (within 1 week):**

5. **Fix the SQL injection** — replace concatenated queries with parameterised/prepared statements throughout the app.
6. **Hash all stored passwords** — migrate to `bcrypt` or `argon2`, force password reset for all 16 users.
7. **Rotate all SSH credentials** — replace with strong unique passwords (or better, SSH key-based auth).
8. **Audit `/etc/sudoers`** — apply the principle of least privilege; revoke unnecessary `sudo` grants.

**Strategic (within 1 month):**

9. **Network segmentation** — isolate the public-facing host from internal systems via firewall/VLAN.
10. **Patch management process** — establish a recurring patching cadence (monthly minimum, weekly for high-severity).
11. **Mandate SSH key-based auth** + disable password authentication system-wide.
12. **Continuous vulnerability scanning** — deploy OpenVAS / Nessus / similar to catch regressions.
13. **Log aggregation + SIEM** — at minimum centralised syslog forwarding for forensic and detection purposes.
14. **Quarterly penetration tests** — third-party assessment of any internet-facing infrastructure.

---

## 🛠️ Tools Used

`arp-scan` · `nmap` · `Metasploit Framework` (multiple modules) · `Netcat` · manual SQL injection payloads · `SSH` · Linux post-exploitation enumeration

---

## 📚 References

- OWASP Top 10 — A03:2021 (Injection), A01:2021 (Broken Access Control), A06:2021 (Vulnerable Components)
- MITRE ATT&CK — T1190 (Exploit Public-Facing Application), T1078 (Valid Accounts), T1548 (Abuse Elevation Control), T1505 (Server Software Component)
- Drupalgeddon explained — https://www.drupal.org/SA-CORE-2014-005
- UnrealIRCd backdoor advisory — https://www.unrealircd.org/txt/unrealsecadvisory.20100612.txt
- ProFTPD ModCopy advisory — http://bugs.proftpd.org/show_bug.cgi?id=4169
