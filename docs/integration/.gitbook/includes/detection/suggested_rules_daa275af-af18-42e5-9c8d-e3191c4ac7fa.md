### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **NeroSwarm Honeypot**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x NeroSwarm Honeypot on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_daa275af-af18-42e5-9c8d-e3191c4ac7fa_do_not_edit_manually.json)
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
<summary>Backup Catalog Deleted</summary>

The rule detects when the Backup Catalog has been deleted. It means the administrators will not be able to access any backups that were created earlier to perform recoveries. This is often being done using the wbadmin.exe tool.

- **Effort:** intermediate

</details>

<details>
<summary>Computer Account Deleted</summary>

Detects computer account deletion.

- **Effort:** master

</details>

<details>
<summary>Correlation Admin Files Checked On Network Share</summary>

Detects requests to multiple admin files on a network share. This could be an attacker performing reconnaissance steps on the system.

- **Effort:** advanced

</details>

<details>
<summary>Covenant Default HTTP Beaconing</summary>

Detects potential Covenant communications through the user-agent and specific urls

- **Effort:** intermediate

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
<summary>Discord Suspicious Download</summary>

Discord is a messaging application. It allows users to create their own communities to share messages and attachments. Those attachments have little to no overview and can be downloaded by almost anyone, which has been abused by attackers to host malicious payloads.

- **Effort:** advanced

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
<summary>Internet Scanner</summary>

Detects known scanner IP addresses. Alert is only raised when the scan hits an opened port, on TCP or UDP. This could be a very noisy rule, so be careful to check your detection perimeter before activation.

- **Effort:** master

</details>

<details>
<summary>Internet Scanner Target</summary>

Detects known scanner IP addresses. Alert is only raised when the scan hits an opened port, on TCP or UDP and group by target address. This could be a very noisy rule, so be careful to check your detection perimeter before activation.

- **Effort:** master

</details>

<details>
<summary>Koadic MSHTML Command</summary>

Detects Koadic payload using MSHTML module

- **Effort:** intermediate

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
<summary>Nimbo-C2 User Agent</summary>

Nimbo-C2 Uses an unusual User-Agent format in its implants.

- **Effort:** intermediate

</details>

<details>
<summary>Password Change On Directory Service Restore Mode (DSRM) Account</summary>

The Directory Service Restore Mode (DSRM) account is a local administrator account on Domain Controllers. Attackers may change the password to gain persistence.

- **Effort:** intermediate

</details>

<details>
<summary>Possible Replay Attack</summary>

This event can be a sign of Kerberos replay attack or, among other things, network device configuration or routing problems.

- **Effort:** master

</details>

<details>
<summary>Potential Azure AD Phishing Page (Adversary-in-the-Middle)</summary>

Detects an HTTP request to an URL typical of the Azure AD authentication flow, but towards a domain that is not one the legitimate Microsoft domains used for Azure AD authentication.

- **Effort:** intermediate

</details>

<details>
<summary>Potential Bazar Loader User-Agents</summary>

Detects potential Bazar loader communications through the user-agent

- **Effort:** elementary

</details>

<details>
<summary>Potential Lemon Duck User-Agent</summary>

Detects LemonDuck user agent. The format used two sets of alphabetical characters separated by dashes, for example "User-Agent: Lemon-Duck-[A-Z]-[A-Z]".

- **Effort:** elementary

</details>

<details>
<summary>Potential LokiBot User-Agent</summary>

Detects potential LokiBot communications through the user-agent

- **Effort:** intermediate

</details>

<details>
<summary>Process Trace Alteration</summary>

PTrace syscall provides a means by which one process ("tracer") may observe and control the execution of another process ("tracee") and examine and change the tracee's memory and registers. Attacker might want to abuse ptrace functionnality to analyse memory process. It requires to be admin or set ptrace_scope to 0 to allow all user to trace any process.

- **Effort:** advanced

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
<summary>Sekoia.io EICAR Detection</summary>

Detects observables in Sekoia.io CTI tagged as EICAR, which are fake samples meant to test detection.

- **Effort:** master

</details>

<details>
<summary>Sigma Intelligence Arcane Stealer HTTP Communication</summary>

Detects potential Arcane Stealer communications through the User-Agent.

- **Effort:** elementary

</details>

<details>
<summary>Sigma Intelligence Pangolin8RAT Working Directory File Artifacts</summary>

Detects access to filesystem artifacts associated with Pangolin8RAT.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious PROCEXP152.sys File Created In Tmp</summary>

Detects the creation of the PROCEXP152.sys file in the application-data local temporary folder. This driver is used by Sysinternals Process Explorer but also by KDU (https://github.com/hfiref0x/KDU) or Ghost-In-The-Logs (https://github.com/bats3c/Ghost-In-The-Logs), which uses KDU. Note - Clever attackers may easily bypass this detection by just renaming the driver filename. Therefore just Medium-level and don't rely on it.

- **Effort:** advanced

</details>

<details>
<summary>TOR Usage</summary>

Detects TOR usage, based on the IP address and the destination port (filtered on NTP). TOR is short for The Onion Router, and it gets its name from how it works. TOR intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** master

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
