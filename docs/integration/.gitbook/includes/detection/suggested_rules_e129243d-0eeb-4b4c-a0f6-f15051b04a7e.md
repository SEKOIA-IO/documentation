### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **CyberArk Audit Logs**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x CyberArk Audit Logs on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_e129243d-0eeb-4b4c-a0f6-f15051b04a7e_do_not_edit_manually.json)
<details>
<summary>Account Added To A Security Enabled Group</summary>

Detection in order to investigate who has added a specific Domain User in Domain Admins or Group Policy Creator Owners (Security event 4728)

- **Effort:** master

</details>

<details>
<summary>Account Removed From A Security Enabled Group</summary>

Detection in order to investigate who has removed a specific Domain User in Domain Admins or Group Policy Creator Owners (Security event 4729)

- **Effort:** master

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
<summary>Backup Catalog Deleted</summary>

The rule detects when the Backup Catalog has been deleted. It means the administrators will not be able to access any backups that were created earlier to perform recoveries. This is often being done using the wbadmin.exe tool.

- **Effort:** intermediate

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
<summary>Computer Account Deleted</summary>

Detects computer account deletion.

- **Effort:** master

</details>

<details>
<summary>Cookies Deletion</summary>

Detects when cookies are deleted by a suspicious process.

- **Effort:** master

</details>

<details>
<summary>Credential Dump Tools Related Files</summary>

Detects processes or file names related to credential dumping tools and the dropped files they generate by default.

- **Effort:** advanced

</details>

<details>
<summary>Cron Files Alteration</summary>

Cron Files and Cron Directory alteration used by attacker for persistency or privilege escalation. To ensure full performance on this rule, `auditbeat` intake must be configure with the module `file_integrity` containing path mentionned in the pattern.

- **Effort:** advanced

</details>

<details>
<summary>Cryptomining</summary>

Detection of domain names potentially related to cryptomining activities.

- **Effort:** master

</details>

<details>
<summary>DHCP Server Error Failed Loading the CallOut DLL</summary>

This rule detects a DHCP server error in which a specified Callout DLL (in registry) could not be loaded.

- **Effort:** intermediate

</details>

<details>
<summary>DHCP Server Loaded the CallOut DLL</summary>

This rule detects a DHCP server in which a specified Callout DLL (in registry) was loaded. This would indicate a succesful attack against DHCP service allowing to disrupt the service or alter the integrity of the responses.

- **Effort:** intermediate

</details>

<details>
<summary>DNS Server Error Failed Loading The ServerLevelPluginDLL</summary>

This rule detects a DNS server error in which a specified plugin DLL (in registry) could not be loaded. This requires the dedicated Windows event provider Microsoft-Windows-DNS-Server-Service.

- **Effort:** master

</details>

<details>
<summary>Domain Trust Created Or Removed</summary>

A trust was created or removed to a domain. An attacker could perform that in order to do lateral movement easily between domains or shutdown the ability of two domains to communicate.

- **Effort:** advanced

</details>

<details>
<summary>Dynamic DNS Contacted</summary>

Detect communication with dynamic dns domain. This kind of domain is often used by attackers. This rule can trigger false positive in non-controlled environment because dynamic dns is not always malicious.

- **Effort:** master

</details>

<details>
<summary>Exfiltration Domain</summary>

Detects traffic toward a domain flagged as a possible exfiltration vector.

- **Effort:** master

</details>

<details>
<summary>HackTools Suspicious Names</summary>

Quick-win rule to detect the default process names or file names of several HackTools.

- **Effort:** advanced

</details>

<details>
<summary>Impacket Addcomputer</summary>

Detects suspicious computer account creation based on impacket default pattern

- **Effort:** intermediate

</details>

<details>
<summary>Mass User And Computer Account Deleted</summary>

Detects when mutiple user and computer accounts are deleted in a short time.

- **Effort:** master

</details>

<details>
<summary>Microsoft Defender Antivirus History Deleted</summary>

Windows Defender history has been deleted. Could be an attempt by an attacker to remove its traces.

- **Effort:** master

</details>

<details>
<summary>Microsoft Defender Antivirus Tampering Detected</summary>

Detection of Windows Defender Tampering, from definitions' deletion to deactivation of parts or all of Defender.

- **Effort:** advanced

</details>

<details>
<summary>Microsoft Defender Antivirus Threat Detected</summary>

Detection of a windows defender alert indicating the presence of potential malware

- **Effort:** advanced

</details>

<details>
<summary>NTDS.dit File In Suspicious Directory</summary>

The file NTDS.dit is supposed to be located mainly in C:\Windows\NTDS. The rule checks whether the file is in a legitimate directory or not (through file creation events). This is usually really suspicious and could indicate an attacker trying copy the file to then look for users password hashes.

- **Effort:** advanced

</details>

<details>
<summary>OneNote Embedded File</summary>

Detects creation or uses of OneNote embedded files with unusual extensions.  

- **Effort:** intermediate

</details>

<details>
<summary>Package Manager Alteration</summary>

Package manager (eg: apt, yum) can be altered to install malicious software. To ensure full performance on this rule, `auditbeat` intake must be configure with the module `file_integrity` containing path mentionned in the pattern.

- **Effort:** advanced

</details>

<details>
<summary>Password Change On Directory Service Restore Mode (DSRM) Account</summary>

The Directory Service Restore Mode (DSRM) account is a local administrator account on Domain Controllers. Attackers may change the password to gain persistence.

- **Effort:** intermediate

</details>

<details>
<summary>PasswordDump SecurityXploded Tool</summary>

Detects the execution of the PasswordDump SecurityXploded Tool

- **Effort:** elementary

</details>

<details>
<summary>Possible Replay Attack</summary>

This event can be a sign of Kerberos replay attack or, among other things, network device configuration or routing problems.

- **Effort:** master

</details>

<details>
<summary>Process Trace Alteration</summary>

PTrace syscall provides a means by which one process ("tracer") may observe and control the execution of another process ("tracee") and examine and change the tracee's memory and registers. Attacker might want to abuse ptrace functionnality to analyse memory process. It requires to be admin or set ptrace_scope to 0 to allow all user to trace any process.

- **Effort:** advanced

</details>

<details>
<summary>RTLO Character</summary>

Detects RTLO (Right-To-Left character) in file and process names.

- **Effort:** elementary

</details>

<details>
<summary>Remote Access Tool Domain</summary>

Detects traffic toward a domain flagged as a Remote Administration Tool (RAT).

- **Effort:** master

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
<summary>SEKOIA.IO Intelligence Feed</summary>

Detect threats based on indicators of compromise (IOCs) collected by SEKOIA's Threat and Detection Research team.

- **Effort:** elementary

</details>

<details>
<summary>SSH Authorized Key Alteration</summary>

The file authorized_keys is used by SSH server to identify SSH keys that are authorized to connect to the host, alteration of one of those files might indicate a user compromision.

- **Effort:** advanced

</details>

<details>
<summary>Sekoia.io EICAR Detection</summary>

Detects observables in Sekoia.io CTI tagged as EICAR, which are fake samples meant to test detection.

- **Effort:** master

</details>

<details>
<summary>Sigma Intelligence Pangolin8RAT Working Directory File Artifacts</summary>

Detects access to filesystem artifacts associated with Pangolin8RAT.

- **Effort:** intermediate

</details>

<details>
<summary>Sign-In Via Known AiTM Phishing Kit</summary>

Detects a sign-in attempt from an IP address belonging to a known adversary-in-the-middle phishing kit.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious File Name</summary>

Detects suspicious file name possibly linked to malicious tool.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious PROCEXP152.sys File Created In Tmp</summary>

Detects the creation of the PROCEXP152.sys file in the application-data local temporary folder. This driver is used by Sysinternals Process Explorer but also by KDU (https://github.com/hfiref0x/KDU) or Ghost-In-The-Logs (https://github.com/bats3c/Ghost-In-The-Logs), which uses KDU. Note - Clever attackers may easily bypass this detection by just renaming the driver filename. Therefore just Medium-level and don't rely on it.

- **Effort:** advanced

</details>

<details>
<summary>TOR Usage Generic Rule</summary>

Detects TOR usage globally, whether the IP is a destination or source. TOR is short for The Onion Router, and it gets its name from how it works. TOR intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** master

</details>

<details>
<summary>User Account Created</summary>

Detects user creation on windows servers, which shouldn't happen in an Active Directory environment. Apply this on your windows server logs and not on your DC logs. One default account `defaultuser0` is excluded as only used during Windows set-up. This detection use Security Event ID 4720. 

- **Effort:** master

</details>

<details>
<summary>User Account Deleted</summary>

Detects local user deletion

- **Effort:** master

</details>

<details>
<summary>WCE wceaux.dll Creation</summary>

Detects wceaux.dll creation while Windows Credentials Editor (WCE) is executed.

- **Effort:** intermediate

</details>

<details>
<summary>Webshell Creation</summary>

Detects possible webshell file creation. It requires File Creation monitoring, which can be done using Sysmon's Event ID 11. However the recommended SwiftOnSecurity configuration does not fully cover the needs for this rule, it needs to be updated with the proper file names extensions.

- **Effort:** master

</details>
