### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **Cybereason EDR**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x Cybereason EDR on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_9f89b634-0531-437b-b060-a9d9f2d270db_do_not_edit_manually.json)
<details>
<summary>Active Directory Data Export Using Csvde</summary>

Detects the use of Csvde, a command-line tool from Windows Server that can be used to export Active Directory data to CSV files. This export doesn't include password hashes, but can be used as a discovery tool to enumerate users, machines and group memberships.

- **Effort:** elementary

</details>

<details>
<summary>AdFind Usage</summary>

Detects the usage of the AdFind tool. AdFind.exe is a free tool that extracts information from Active Directory.  Wizard Spider (Bazar, TrickBot, Ryuk), FIN6 and MAZE operators have used AdFind.exe to collect information about Active Directory organizational units and trust objects 

- **Effort:** elementary

</details>

<details>
<summary>Adexplorer Usage</summary>

Detects the usage of Adexplorer, a legitimate tool from the Sysinternals suite that could be abused by attackers as it can saves snapshots of the Active Directory Database.

- **Effort:** advanced

</details>

<details>
<summary>Adidnsdump Enumeration</summary>

Detects use of the tool adidnsdump for enumeration and discovering DNS records.

- **Effort:** advanced

</details>

<details>
<summary>Advanced IP Scanner</summary>

Detects the use of Advanced IP Scanner. Seems to be a popular tool for ransomware groups.

- **Effort:** master

</details>

<details>
<summary>Bloodhound and Sharphound Tools Usage</summary>

Detects default process names and default command line parameters used by Bloodhound and Sharphound tools.

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2017-11882 Microsoft Office Equation Editor Vulnerability</summary>

Detects the exploitation of CVE-2017-11882 vulnerability. The Microsoft Office Equation Editor has no reason to do a network request or drop an executable file. This requires a sysmon configuration with file and network events.

- **Effort:** master

</details>

<details>
<summary>CVE-2021-34527 PrintNightmare Suspicious Actions From Spoolsv</summary>

Detects suspicious image loads and file creations from the spoolsv process which could be a sign of an attacker trying to exploit the PrintNightmare vulnerability, CVE-2021-34527. A remote code execution vulnerability exists when the Windows Print Spooler service improperly performs privileged file operations. An attacker who successfully exploited this vulnerability could run arbitrary code with SYSTEM privileges. This works as well as a Local Privilege escalation vulnerability. To fully work the rule requires to log for Loaded DLLs and File Creations, which can be done respectively using the Sysmon's event IDs 7 and 11.

- **Effort:** master

</details>

<details>
<summary>Certificate Authority Modification</summary>

Installation of new certificate(s) in the Certificate Authority can be used to trick user when spoofing website or to add trusted destinations.

- **Effort:** master

</details>

<details>
<summary>Certify Or Certipy</summary>

Detects the use of certify and certipy which are two different tools used to enumerate and abuse Active Directory Certificate Services.

- **Effort:** advanced

</details>

<details>
<summary>Cobalt Strike Default Beacons Names</summary>

Detects the default names of Cobalt Strike beacons / payloads.

- **Effort:** intermediate

</details>

<details>
<summary>Credential Dump Tools Related Files</summary>

Detects processes or file names related to credential dumping tools and the dropped files they generate by default.

- **Effort:** advanced

</details>

<details>
<summary>Cybereason EDR Alert</summary>

Cybereason EDR telemetry has raised an alert

- **Effort:** master

</details>

<details>
<summary>Cybereason EDR Malware Detection</summary>

Cybereason EDR telemetry has detected a malware

- **Effort:** master

</details>

<details>
<summary>Discovery Commands Correlation</summary>

Detects some frequent discovery commands used by some ransomware operators.

- **Effort:** intermediate

</details>

<details>
<summary>Elevated Shell Launched By Browser</summary>

Detects when openwith.exe is launched with privileges followed by a browser launching an elevated shell. Related to the CVE-2024-38014.

- **Effort:** master

</details>

<details>
<summary>Enable Root Account With Dsenableroot</summary>

Detects when root is enabled. Attackers can use this as a mean of persistence since root is disabled by default.

- **Effort:** elementary

</details>

<details>
<summary>Exfiltration And Tunneling Tools Execution</summary>

Execution of well known tools for data exfiltration and tunneling

- **Effort:** advanced

</details>

<details>
<summary>HTA Infection Chains</summary>

Detect the creation of a ZIP file and an HTA file as it is often used in infection chains. Furthermore it also detects the use of suspicious processes launched by explorer.exe combined with the creation of an HTA file, since it is also often used in infection chains (LNK - HTA for instance).

- **Effort:** advanced

</details>

<details>
<summary>HTML Smuggling Suspicious Usage</summary>

Based on several samples from different botnets, this rule aims at detecting HTML infection chain by looking for HTML created files followed by suspicious files being executed.

- **Effort:** advanced

</details>

<details>
<summary>HackTools Suspicious Names</summary>

Quick-win rule to detect the default process names or file names of several HackTools.

- **Effort:** advanced

</details>

<details>
<summary>Hijack Legit RDP Session To Move Laterally</summary>

Identifies suspicious file creations in the startup folder of a remote system. An adversary could abuse this to move laterally by dropping a malicious script or executable that will be executed after a reboot or user logon.

- **Effort:** intermediate

</details>

<details>
<summary>ISO LNK Infection Chain</summary>

Detection of an ISO (or any other similar archive file) downloaded file, followed by a child-process of explorer, which is characteristic of an infection using an ISO containing an LNK file. For events with `host.name`.

- **Effort:** master

</details>

<details>
<summary>Information Stealer Downloading Legitimate Third-Party DLLs</summary>

Detects operations that involved legitimate third-party DLLs used by information-stealing malware for data collection on the infected host. This detection rule correlates at least 7 events including the following DLLs - freebl3.dll, vcruntime140.dll, msvcp140.dll, nss3.dll, sqlite3.dll, softokn3.dll, mozglue.dll and libcurl.dll. This behaviour matches activities of several widespread stealer like Vidar, Raccoon Stealer v2, Mars Stealer, etc.

- **Effort:** intermediate

</details>

<details>
<summary>Kernel Module Alteration</summary>

Kernel module installation can be used to configure system settings to automatically execute a program during system boot or logon to maintain persistence or gain higher-level privileges on compromised systems. The prerequisites are to enable monitoring of the finit_module, init_module, delete_module syscalls using Auditbeat.

- **Effort:** advanced

</details>

<details>
<summary>Microsoft Exchange Server Creating Unusual Files</summary>

Look for Microsoft Exchange Server’s Unified Messaging service creating non-standard content on disk, which could indicate web shells or other malicious content, suggesting exploitation of CVE-2021-26858 vulnerability

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Office Creating Suspicious File</summary>

Detects Microsoft Office process (word, excel, powerpoint) creating a suspicious file which corresponds to a script or an executable. This behavior highly corresponds to an executed macro which loads an installation script or a malware payload. The rule requires to log for File Creations to work properly, which can be done through Sysmon Event ID 11.

- **Effort:** master

</details>

<details>
<summary>NTDS.dit File In Suspicious Directory</summary>

The file NTDS.dit is supposed to be located mainly in C:\Windows\NTDS. The rule checks whether the file is in a legitimate directory or not (through file creation events). This is usually really suspicious and could indicate an attacker trying copy the file to then look for users password hashes.

- **Effort:** advanced

</details>

<details>
<summary>Network Scanning and Discovery</summary>

Tools and command lines used for network discovery from current system

- **Effort:** advanced

</details>

<details>
<summary>Network Sniffing</summary>

List of common tools used for network packages sniffing

- **Effort:** advanced

</details>

<details>
<summary>Network Sniffing Windows</summary>

Network sniffing refers to using the network interface on a system to monitor or capture information sent over a wired or wireless connection. An adversary may place a network interface into promiscuous mode to passively access data in transit over the network, or use span ports to capture a larger amount of data.

- **Effort:** intermediate

</details>

<details>
<summary>NlTest Usage</summary>

Detects attempts to gather information on domain trust relationships that may be used to identify lateral movement opportunities. These command lines were observed in numerous attacks, but also sometimes from legitimate administrators for debugging purposes. The rule does not cover very basics commands but rather the ones that are interesting for attackers to gather information on a domain.

- **Effort:** advanced

</details>

<details>
<summary>OneNote Embedded File</summary>

Detects creation or uses of OneNote embedded files with unusual extensions.  

- **Effort:** intermediate

</details>

<details>
<summary>OneNote Suspicious Children Process</summary>

In January 2023, a peak of attacks using .one files was observed in the wild. This rule tries to detect the effect of such attempts using this technique.

- **Effort:** advanced

</details>

<details>
<summary>PasswordDump SecurityXploded Tool</summary>

Detects the execution of the PasswordDump SecurityXploded Tool

- **Effort:** elementary

</details>

<details>
<summary>Process Trace Alteration</summary>

PTrace syscall provides a means by which one process ("tracer") may observe and control the execution of another process ("tracee") and examine and change the tracee's memory and registers. Attacker might want to abuse ptrace functionnality to analyse memory process. It requires to be admin or set ptrace_scope to 0 to allow all user to trace any process.

- **Effort:** advanced

</details>

<details>
<summary>PsExec Process</summary>

Detects PsExec execution, command line which contains pstools or installation of the PsExec service. PsExec is a SysInternals which can be used to execute a program on another computer. The tool is as much used by attackers as by administrators. 

- **Effort:** advanced

</details>

<details>
<summary>RDP Session Discovery</summary>

Detects use of RDP session discovery via qwinsta or quser. Used by some threat actors to know if someone is working via RDP on a server.

- **Effort:** advanced

</details>

<details>
<summary>RTLO Character</summary>

Detects RTLO (Right-To-Left character) in file and process names.

- **Effort:** elementary

</details>

<details>
<summary>Remote Monitoring and Management Software - AnyDesk</summary>

Detect artifacts related to the installation or execution of the Remote Monitoring and Management tool AnyDesk.

- **Effort:** master

</details>

<details>
<summary>Remote Monitoring and Management Software - Atera</summary>

Detect artifacts related to the installation or execution of the Remote Monitoring and Management tool Atera.

- **Effort:** master

</details>

<details>
<summary>Sigma Intelligence Pangolin8RAT Working Directory File Artifacts</summary>

Detects access to filesystem artifacts associated with Pangolin8RAT.

- **Effort:** intermediate

</details>

<details>
<summary>SolarWinds Suspicious File Creation</summary>

Detects SolarWinds process creating a file with a suspicious extension. The process solarwinds.businesslayerhost.exe created an unexpected file whose extension is ".exe", ".ps1", ".jpg", ".png" or ".dll".

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Desktopimgdownldr Execution</summary>

Detects a suspicious Desktopimgdownldr execution. Desktopimgdownldr.exe is a Windows binary used to configure lockscreen/desktop image and can be abused to download malicious file.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Double Extension</summary>

Detects suspicious use of an .exe extension after a non-executable file extension like .pdf.exe, a set of spaces or underlines to cloak the executable file in spearphishing campaigns

- **Effort:** advanced

</details>

<details>
<summary>Suspicious PROCEXP152.sys File Created In Tmp</summary>

Detects the creation of the PROCEXP152.sys file in the application-data local temporary folder. This driver is used by Sysinternals Process Explorer but also by KDU (https://github.com/hfiref0x/KDU) or Ghost-In-The-Logs (https://github.com/bats3c/Ghost-In-The-Logs), which uses KDU. Note - Clever attackers may easily bypass this detection by just renaming the driver filename. Therefore just Medium-level and don't rely on it.

- **Effort:** advanced

</details>

<details>
<summary>System Info Discovery</summary>

System info discovery, attempt to detects basic command use to fingerprint a host.

- **Effort:** master

</details>

<details>
<summary>WCE wceaux.dll Creation</summary>

Detects wceaux.dll creation while Windows Credentials Editor (WCE) is executed.

- **Effort:** intermediate

</details>

<details>
<summary>WMI Persistence Script Event Consumer File Write</summary>

Detects file writes through WMI script event consumer.

- **Effort:** advanced

</details>

<details>
<summary>Webshell Creation</summary>

Detects possible webshell file creation. It requires File Creation monitoring, which can be done using Sysmon's Event ID 11. However the recommended SwiftOnSecurity configuration does not fully cover the needs for this rule, it needs to be updated with the proper file names extensions.

- **Effort:** master

</details>

<details>
<summary>ZIP LNK Infection Chain</summary>

Detection of an ZIP download followed by a child-process of explorer, followed by multiple Windows processes.This is widely used as an infection chain mechanism.

- **Effort:** advanced

</details>
