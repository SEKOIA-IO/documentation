### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **Windows**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x Windows on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_9281438c-f7c3-4001-9bcc-45fd108ba1be_do_not_edit_manually.json)
<details>
<summary>ACLight Discovering Privileged Accounts</summary>

Detects use of ACLight tool. This tool aims to discover privileged accounts by scanning the network.

- **Effort:** advanced

</details>

<details>
<summary>AD Object WriteDAC Access</summary>

Detects WRITE_DAC access to a domain object. This requires Windows Event ID 4662.

- **Effort:** advanced

</details>

<details>
<summary>AD Privileged Users Or Groups Reconnaissance</summary>

Detect privileged users or groups reconnaissance based on 4661 Event ID and known privileged users or groups SIDs. If the user account name is not a known admin it is suspicious.

- **Effort:** master

</details>

<details>
<summary>AD User Enumeration</summary>

Detects access to a domain user from a non-machine account. This requires Windows Security Event ID 4662 and could be triggered by some administrators configuring new users.

- **Effort:** master

</details>

<details>
<summary>AMSI Deactivation Using Registry Key</summary>

The rule detects attempts to deactivate/disable the AMSI provider by deleting the associated registry key.

- **Effort:** master

</details>

<details>
<summary>APT29 Fake Google Update Service Install</summary>

This method detects malicious services mentioned in APT29 report by FireEye. The legitimate path for the Google update service is C:\Program Files (x86)\Google\Update\GoogleUpdate.exe so the service names and executable locations used by APT29 are specific enough to be detected in log files.

- **Effort:** elementary

</details>

<details>
<summary>Abusing Azure Browser SSO</summary>

Detects abusing Azure Browser SSO by requesting OAuth 2.0 refresh tokens for an Azure-AD-authenticated Windows user (i.e. the machine is joined to Azure AD and a user logs in with their Azure AD account) wanting to perform SSO authentication in the browser. An attacker can use this to authenticate to Azure AD in a browser as that user. This technique leverages the COM object (CoCreateInstance), which loads the DLL "C:\Windows\System32\MicrosoftAccountTokenProvider.dll", to get an authentication token. Monitoring the load of this DLL can detect an attacker abusing this technique. More details on this technique are available in the article in the source section. The prerequisite is to log for Loaded DLLs, it can be done using the Sysmon Event ID 7 (DLL image loaded by process). 

- **Effort:** master

</details>

<details>
<summary>AccCheckConsole Executing Dll</summary>

Detects suspicious LOLBIN AccCheckConsole execution with parameters as used to load an arbitrary DLL.

- **Effort:** advanced

</details>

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
<summary>Account Tampering - Suspicious Failed Logon Reasons</summary>

This method uses uncommon error codes on failed logons to determine suspicious activity and tampering with accounts that have been disabled or somehow restricted. Depending on the network environment some failed logons Status can be added to the list.

- **Effort:** advanced

</details>

<details>
<summary>Active Directory Data Export Using Csvde</summary>

Detects the use of Csvde, a command-line tool from Windows Server that can be used to export Active Directory data to CSV files. This export doesn't include password hashes, but can be used as a discovery tool to enumerate users, machines and group memberships.

- **Effort:** elementary

</details>

<details>
<summary>Active Directory Database Dump Via Ntdsutil</summary>

Detects the dump of ntdis.dit database by using the utility ntdsutil.exe. NTDS.dit database stores Active Directory data, including passwords hashes for all users in the domain.

- **Effort:** elementary

</details>

<details>
<summary>Active Directory Delegate To KRBTGT Service</summary>

Detects potential persistence installation from an already compromised administrator domain account. The attacker will create a TGT and abuse a service account with the constrained delegation and update it with the krbtgt service. The detection relies on the Event ID 4738.

- **Effort:** intermediate

</details>

<details>
<summary>Active Directory Replication User Backdoor</summary>

Backdooring domain object to grant the rights associated with DCSync to regular user or machine account, this technics is often used to give ResetPassword or WriteMembers or DCSync permission(s) for persistency on a domain.

- **Effort:** intermediate

</details>

<details>
<summary>Active Directory Replication from Non Machine Account</summary>

Detects potential abuse of Active Directory Replication Service (ADRS) from a non machine account to request credentials. It requires a configuration step where the legit service account should be added to the exclusion list.

- **Effort:** master

</details>

<details>
<summary>Active Directory Shadow Credentials</summary>

Detects alternative credentials material adding. Attackers can abuse msDS-KeyCredentialLink and create a key pair to obtain a persistent and stealthy access to the target user or computer.

- **Effort:** elementary

</details>

<details>
<summary>Active Directory User Backdoors</summary>

Detects scenarios where the attacker controls another user or computer account without having to use their credentials.

- **Effort:** intermediate

</details>

<details>
<summary>AdFind Usage</summary>

Detects the usage of the AdFind tool. AdFind.exe is a free tool that extracts information from Active Directory.  Wizard Spider (Bazar, TrickBot, Ryuk), FIN6 and MAZE operators have used AdFind.exe to collect information about Active Directory organizational units and trust objects 

- **Effort:** elementary

</details>

<details>
<summary>Add User to Privileged Group</summary>

Add user in a potential privileged group which can be used to elevate privileges on the system.

- **Effort:** advanced

</details>

<details>
<summary>Address Space Layout Randomization (ASLR) Alteration</summary>

ASLR is a security feature used by the Operating System to mitigate memory exploit, attacker might want to disable it

- **Effort:** intermediate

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
<summary>Admin Share Access</summary>

Detects access to $ADMIN share. The advanced audit policy setting "Object Access > Audit File Share" must be configured for Success/Failure. Also be very cautious to previously check if this is not commonly used by your administrators as to remotely manage your computers.

- **Effort:** master

</details>

<details>
<summary>Admin User RDP Remote Logon</summary>

Detects remote login through Remote Desktop Protocol (RDP) by Administrator user depending on internal pattern. Check before activation the identifiable administrators usernames (pattern or special unique character ("Admin*") to adapt and add some filtering.

- **Effort:** master

</details>

<details>
<summary>Advanced IP Scanner</summary>

Detects the use of Advanced IP Scanner. Seems to be a popular tool for ransomware groups.

- **Effort:** master

</details>

<details>
<summary>Alternate PowerShell Hosts Pipe</summary>

Detects alternate PowerShell hosts potentially bypassing detections looking for powershell.exe. Prerequisites are logging for PipeEvents in Sysmon config.

- **Effort:** advanced

</details>

<details>
<summary>Antivirus Exploitation Framework Detection</summary>

Detects a highly relevant Antivirus alert that reports an exploitation framework. This is based on Windows Defender logs (Event ID 1116 and 1117). 

- **Effort:** elementary

</details>

<details>
<summary>Antivirus Password Dumper Detection</summary>

Detects a highly relevant Antivirus alert that reports a password dumper. This detection relies on Windows Defender events logs. This is based on Windows Defender logs (Event ID 1116 and 1117).

- **Effort:** elementary

</details>

<details>
<summary>Antivirus Relevant File Paths Alerts</summary>

Detects an Antivirus alert in a highly relevant file path or with a relevant file name. This is only based on Windows Defender events.

- **Effort:** master

</details>

<details>
<summary>Antivirus Web Shell Detection</summary>

Detects a highly relevant Antivirus alert that reports a web shell. This is based on Windows Defender logs (Event ID 1116 and 1117).

- **Effort:** elementary

</details>

<details>
<summary>AppleScript Password Prompt</summary>

Detects when a prompt is displayed to gain credentials. This technique is used by MacOS malware to obtain the user's password.

- **Effort:** advanced

</details>

<details>
<summary>Aspnet Compiler</summary>

Detects the starts of aspnet compiler.

- **Effort:** advanced

</details>

<details>
<summary>Attempt to Disable Gatekeeper Execution Control</summary>

Detects attempts to disable Gatekeeper through the command line. Gatekeeper is a macOS feature designed to ensure that only trusted, signed software can be executed.

- **Effort:** elementary

</details>

<details>
<summary>Audio Capture via PowerShell</summary>

Detects audio capture via PowerShell Cmdlet

- **Effort:** intermediate

</details>

<details>
<summary>Audit CVE Event</summary>

Detects events generated by Windows to indicate the exploitation of a known vulnerability.

- **Effort:** elementary

</details>

<details>
<summary>AutoIt3 Execution From Suspicious Folder</summary>

Detects AutoIt3 execution from an unusual/suspicious folder. Legitimate folders are "Program Files" and "AppData\\Local". AutoIt3.exe is a legitimate process used to execute AutoIt program files, which are used by legitimate software, custom scripts, but also malware. Finding AutoIt3 execution from unusual/suspicious folder can help detect malware activities, such as DarkGate execution. The detection rule can be tailored to your environment and your use of AutoIt3 by filtering out folder's execution of legitimate applications or scripts.

- **Effort:** advanced

</details>

<details>
<summary>Autorun Keys Modification</summary>

Detects modification of autostart extensibility point (ASEP) in registry. Prerequisites are Logging for Registry events in the Sysmon configuration (events 12 and 13).

- **Effort:** master

</details>

<details>
<summary>AzureEdge in Command Line</summary>

Detects use of azureedge in the command line.

- **Effort:** advanced

</details>

<details>
<summary>BITSAdmin Download</summary>

Detects command to download file using BITSAdmin, a built-in tool in Windows. This technique is used by several threat actors to download scripts or payloads on infected system.

- **Effort:** advanced

</details>

<details>
<summary>Backup Catalog Deleted</summary>

The rule detects when the Backup Catalog has been deleted. It means the administrators will not be able to access any backups that were created earlier to perform recoveries. This is often being done using the wbadmin.exe tool.

- **Effort:** intermediate

</details>

<details>
<summary>Bazar Loader DGA (Domain Generation Algorithm)</summary>

Detects Bazar Loader domains based on the Bazar Loader DGA

- **Effort:** elementary

</details>

<details>
<summary>BazarLoader Persistence Using Schtasks</summary>

Detects possible BazarLoader persistence using schtasks. BazarLoader will create a Scheduled Task using a specific command line to establish its persistence.

- **Effort:** intermediate

</details>

<details>
<summary>Bloodhound and Sharphound Tools Usage</summary>

Detects default process names and default command line parameters used by Bloodhound and Sharphound tools.

- **Effort:** intermediate

</details>

<details>
<summary>Blue Mockingbird Malware</summary>

Attempts to detect system changes made by Blue Mockingbird

- **Effort:** elementary

</details>

<details>
<summary>Burp Suite Tool Detected</summary>

Burp Suite is a cybersecurity tool. When used as a proxy service, its purpose is to intercept packets and modify them to send them to the server. Burp Collaborator is a network service that Burp Suite uses to help discover many kinds of vulnerabilities (vulnerabilities scanner).

- **Effort:** intermediate

</details>

<details>
<summary>CMSTP Execution</summary>

Detects various indicators of Microsoft Connection Manager Profile Installer execution

- **Effort:** intermediate

</details>

<details>
<summary>CMSTP UAC Bypass via COM Object Access</summary>

Detects UAC Bypass Attempt Using Microsoft Connection Manager Profile Installer Autoelevate-capable COM Objects

- **Effort:** intermediate

</details>

<details>
<summary>COM Hijack Via Sdclt</summary>

Detects changes to 'HKCU\Software\Classes\Folder\shell\open\command\DelegateExecute', to bypass UAC using 'sdclt.exe'.

- **Effort:** intermediate

</details>

<details>
<summary>CVE 2022-1292</summary>

The c_rehash script does not properly sanitise shell metacharacters to prevent command injection. This script is distributed by some operating systems in a manner where it is automatically executed. On such operating systems, an attacker could execute arbitrary commands with the privileges of the script.

- **Effort:** advanced

</details>

<details>
<summary>CVE-2017-11882 Microsoft Office Equation Editor Vulnerability</summary>

Detects the exploitation of CVE-2017-11882 vulnerability. The Microsoft Office Equation Editor has no reason to do a network request or drop an executable file. This requires a sysmon configuration with file and network events.

- **Effort:** master

</details>

<details>
<summary>CVE-2019-0708 Scan</summary>

Detects the use of a scanner that discovers targets vulnerable to CVE-2019-0708 RDP RCE aka BlueKeep.

- **Effort:** elementary

</details>

<details>
<summary>CVE-2020-0688 Microsoft Exchange Server Exploit</summary>

Detects the exploitation of CVE-2020-0688. The POC exploit a .NET serialization vulnerability in the Exchange Control Panel (ECP) web page. The vulnerability is due to Microsoft Exchange Server not randomizing the keys on a per-installation basis resulting in them using the same validationKey and decryptionKey values. With knowledge of these, values an attacker can craft a special viewstate to use an OS command to be executed by NT_AUTHORITY\SYSTEM using .NET deserialization. To exploit this vulnerability, an attacker needs to leverage the credentials of an account it had already compromised to authenticate to OWA.

- **Effort:** elementary

</details>

<details>
<summary>CVE-2020-17530 Apache Struts RCE</summary>

Detects the exploitation of the Apache Struts RCE vulnerability (CVE-2020-17530).

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2021-20021 SonicWall Unauthenticated Administrator Access</summary>

Detects the exploitation of SonicWall Unauthenticated Admin Access.

- **Effort:** advanced

</details>

<details>
<summary>CVE-2021-20023 SonicWall Arbitrary File Read</summary>

Detects Arbitrary File Read, which can be used with other vulnerabilities as a mean to obtain outputs generated by attackers, or sensitive data.

- **Effort:** advanced

</details>

<details>
<summary>CVE-2021-22893 Pulse Connect Secure RCE Vulnerability</summary>

Detects potential exploitation of the authentication by-pass vulnerability that can allow an unauthenticated user to perform remote arbitrary file execution on the Pulse Connect Secure gateway. It is highly recommended to apply the Pulse Secure mitigations and seach for indicators of compromise on affected servers if you are in doubt over the integrity of your Pulse Connect Secure product.

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2021-34527 PrintNightmare Suspicious Actions From Spoolsv</summary>

Detects suspicious image loads and file creations from the spoolsv process which could be a sign of an attacker trying to exploit the PrintNightmare vulnerability, CVE-2021-34527. A remote code execution vulnerability exists when the Windows Print Spooler service improperly performs privileged file operations. An attacker who successfully exploited this vulnerability could run arbitrary code with SYSTEM privileges. This works as well as a Local Privilege escalation vulnerability. To fully work the rule requires to log for Loaded DLLs and File Creations, which can be done respectively using the Sysmon's event IDs 7 and 11.

- **Effort:** master

</details>

<details>
<summary>Capture a network trace with netsh.exe</summary>

Detects capture a network trace via netsh.exe trace functionality

- **Effort:** advanced

</details>

<details>
<summary>CertOC Loading Dll</summary>

Detects when a user installs certificates by using CertOC.exe to loads the target DLL file.

- **Effort:** intermediate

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
<summary>Chafer (APT 39) Activity</summary>

Detects previous Chafer (APT 39) activity attributed to OilRig as reported in Nyotron report in March 2018.

- **Effort:** intermediate

</details>

<details>
<summary>Change Default File Association</summary>

When a file is opened, the default program used to open the file (also called the file association or handler) is checked. File association selections are stored in the Windows Registry and can be edited by users, administrators, or programs that have Registry access or by administrators using the built-in assoc utility. Applications can modify the file association for a given file extension to call an arbitrary program when a file with the given extension is opened.

- **Effort:** advanced

</details>

<details>
<summary>Check Point Harmony Mobile Application Forbidden</summary>

Detects when someone attempts to access/use a forbidden application.

- **Effort:** master

</details>

<details>
<summary>Chflags Hidden</summary>

Detects the use of the hidden flag by the utility chflags to hide files and directories.

- **Effort:** advanced

</details>

<details>
<summary>Clear EventLogs Through CommandLine</summary>

Detects a command that clears event logs which could indicate an attempt from an attacker to erase its previous traces.

- **Effort:** intermediate

</details>

<details>
<summary>Cmd.exe Used To Run Reconnaissance Commands</summary>

Detects command lines with suspicious args

- **Effort:** advanced

</details>

<details>
<summary>Cmdkey Cached Credentials Recon</summary>

Detects usage of cmdkey to look for cached credentials.

- **Effort:** intermediate

</details>

<details>
<summary>Cobalt Strike DNS Beaconing</summary>

Detects suspicious DNS queries known from Cobalt Strike beacons. The threshold is more than 50 suspicious DNS requests to avoid false positives.

- **Effort:** advanced

</details>

<details>
<summary>Cobalt Strike Default Beacons Names</summary>

Detects the default names of Cobalt Strike beacons / payloads.

- **Effort:** intermediate

</details>

<details>
<summary>Cobalt Strike Default Service Creation Usage</summary>

Detects Cobalt Strike usage from an existing beacon when attacker tries to elevate or move laterally through a service creation.

- **Effort:** elementary

</details>

<details>
<summary>Cobalt Strike Named Pipes</summary>

Detects the pipes established by Cobalt Strike to allow a communication between its beacons.

- **Effort:** master

</details>

<details>
<summary>Commonly Used Commands To Stop Services And Remove Backups</summary>

Detects specific commands used regularly by ransomwares to stop services or remove backups

- **Effort:** master

</details>

<details>
<summary>Component Object Model Hijacking</summary>

Detects component object model hijacking. An attacker can establish persistence with COM objects.

- **Effort:** advanced

</details>

<details>
<summary>Compress Data for Exfiltration via Archiver</summary>

Detects data compressed by specific tools.

- **Effort:** master

</details>

<details>
<summary>Compression Followed By Suppression</summary>

Detects when a file is compressed and deleted.

- **Effort:** advanced

</details>

<details>
<summary>Computer Account Deleted</summary>

Detects computer account deletion.

- **Effort:** master

</details>

<details>
<summary>Container Credential Access</summary>

Adversaries could abuse containers tools to obtain credential like Kubernetes secret or Kubernetes service account access token

- **Effort:** intermediate

</details>

<details>
<summary>Control Panel Items</summary>

Detects the malicious use of a control panel item

- **Effort:** advanced

</details>

<details>
<summary>Cookies Deletion</summary>

Detects when cookies are deleted by a suspicious process.

- **Effort:** master

</details>

<details>
<summary>Copy Of Legitimate System32 Executable</summary>

A script has copied a System32 executable.

- **Effort:** intermediate

</details>

<details>
<summary>Copying Browser Files With Credentials</summary>

Detects copy of sensitive data (passwords, cookies, credit cards) included in web browsers files.

- **Effort:** elementary

</details>

<details>
<summary>Copying Sensitive Files With Credential Data</summary>

Detects copy of files with well-known filenames (sensitive files with credential data) using esentutl. This requires Windows Security event log with the Detailed File Share logging policy enabled.

- **Effort:** elementary

</details>

<details>
<summary>Correlation Admin Files Checked On Network Share</summary>

Detects requests to multiple admin files on a network share. This could be an attacker performing reconnaissance steps on the system.

- **Effort:** advanced

</details>

<details>
<summary>Correlation Impacket Smbexec</summary>

This rule detects the execution of smbexec via the relevant share pattern name 

- **Effort:** elementary

</details>

<details>
<summary>Correlation Internal Kerberos Password Spraying</summary>

Detect multiple Kerberos authentication failed on several account from one source

- **Effort:** master

</details>

<details>
<summary>Correlation Internal Ntlm Password Spraying</summary>

Detect multiple NTLM authentication failed on several account from one source

- **Effort:** master

</details>

<details>
<summary>Correlation Multi Service Disable</summary>

The rule detects a high number of services stopped or de-activated in a short period of time.

- **Effort:** master

</details>

<details>
<summary>Correlation Netcat Infection Chain</summary>

Detect netcat connection to download et execute payload via piped bash

- **Effort:** elementary

</details>

<details>
<summary>Correlation Post Exploitation Patterns Via Winrm</summary>

This rule detects a sequence of post exploitation commands (e.g., whoami, net, ipconfig) executed via WinRM on host within a short timeframe

- **Effort:** intermediate

</details>

<details>
<summary>Correlation Potential DNS Tunnel</summary>

Detects domain name which is longer than 62 characters and requested at least 50 times in a 10 minutes range time. Long domain names are distinctive of DNS tunnels.

- **Effort:** advanced

</details>

<details>
<summary>Correlation PowerShell Suspicious DLL Loading</summary>

Detect some suspicious Windows DLL Loading where some PowerShell activity from the binary itself, followed by the same DLL process spawning other process. This is related to the usage of a PowerShell Named Pipe IPC from the DLL.

- **Effort:** intermediate

</details>

<details>
<summary>Correlation Priv Esc Via Remote Thread</summary>

Detect a process that obtains system privilege via a remote thread

- **Effort:** intermediate

</details>

<details>
<summary>Correlation Remote Local Group Enumeration</summary>

Detects multiple remote listing of local privileged group.

- **Effort:** master

</details>

<details>
<summary>Correlation Supicious Powershell Drop and Exec</summary>

Detects a PowerShell process that download and exec a payload

- **Effort:** intermediate

</details>

<details>
<summary>Correlation Suspicious Authentication Coercer Behavior</summary>

Detect a possible NTLM Relay attack combine with authent coerce

- **Effort:** intermediate

</details>

<details>
<summary>Covenant Default HTTP Beaconing</summary>

Detects potential Covenant communications through the user-agent and specific urls

- **Effort:** intermediate

</details>

<details>
<summary>Creation or Modification of a GPO Scheduled Task</summary>

Detects lateral movement using GPO scheduled task, often used to deploy ransomware at scale. This rule is based on the EventID 5145 which is specific to Windows Servers. The advanced audit policy setting Object Access > Audit Detailed File Share must be configured for Success/Failure.

- **Effort:** intermediate

</details>

<details>
<summary>Credential Dump Tools Related Files</summary>

Detects processes or file names related to credential dumping tools and the dropped files they generate by default.

- **Effort:** advanced

</details>

<details>
<summary>Credential Dumping By LaZagne</summary>

Detects LSASS process access by LaZagne for credential dumping. 

- **Effort:** elementary

</details>

<details>
<summary>Credential Dumping Tools Service Execution</summary>

Detects well-known credential dumping tools execution via service execution

- **Effort:** intermediate

</details>

<details>
<summary>Credential Dumping-Tools Common Named Pipes</summary>

Detects well-known credential dumping tools execution via specific named pipes. Prerequisites: Logging for PipeEvents is needed in Sysmon config

- **Effort:** master

</details>

<details>
<summary>Credential Harvesting Via Vaultcmd.exe</summary>

Detects when the process vaultcmd is used for credential harvesting.

- **Effort:** advanced

</details>

<details>
<summary>Credentials Extraction</summary>

This rule aims to detect the use of a specific command to access some credentials without using mimikatz or another tool.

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
<summary>Csrss Child Found</summary>

The csrss.exe process (csrss stands for Client / Server Runtime Subsystem) is a generic Windows process used to manage windows and Windows graphics. This process  should not create a child process or it is very rare.

- **Effort:** advanced

</details>

<details>
<summary>Csrss Wrong Parent</summary>

The csrss.exe process (csrss stands for Client / Server Runtime Subsystem) is a generic Windows process used to manage windows and Windows graphics. This rule analyse if the parent of this process is a legitimate one or not.

- **Effort:** master

</details>

<details>
<summary>DC Shadow via Service Principal Name (SPN) creation</summary>

Detects DCShadow via new Service Principal Name (SPN) creation 

- **Effort:** intermediate

</details>

<details>
<summary>DCSync Attack</summary>

Detects DCSync attack, it is highly likely that the post-exploitation tool Mimikatz was executed.

- **Effort:** master

</details>

<details>
<summary>DHCP Callout DLL Installation</summary>

Detects the installation of a Callout DLL via CalloutDlls and CalloutEnabled parameter in Registry, which can be used to execute code in context of the DHCP server (restart required).

- **Effort:** intermediate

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
<summary>DLL Load via LSASS Registry Key</summary>

Detects a method to load DLL via LSASS process using an undocumented Registry key. Prerequisites are logging for Registry events. This can be done with Sysmon events 12, 13 and 14 and monitor `SYSTEM\CurrentControlSet\Services`.

- **Effort:** intermediate

</details>

<details>
<summary>DNS Exfiltration and Tunneling Tools Execution</summary>

Well-known DNS exfiltration tools execution

- **Effort:** intermediate

</details>

<details>
<summary>DNS Query For Iplookup</summary>

Detects dns query of observables tagged as iplookup.

- **Effort:** master

</details>

<details>
<summary>DNS Server Error Failed Loading The ServerLevelPluginDLL</summary>

This rule detects a DNS server error in which a specified plugin DLL (in registry) could not be loaded. This requires the dedicated Windows event provider Microsoft-Windows-DNS-Server-Service.

- **Effort:** master

</details>

<details>
<summary>DNS ServerLevelPluginDll Installation</summary>

Detects the installation of a plugin DLL via ServerLevelPluginDll parameter in Windows Registry or in command line, which can be used to execute code in context of the DNS server (restart required). To fully use this rule, prerequesites are logging for Registry events in the Sysmon configuration (events 12, 13 and 14).

- **Effort:** master

</details>

<details>
<summary>DNS Tunnel Technique From MuddyWater</summary>

Detecting DNS Tunnel Activity For Muddywater intrusion set. This is the loading of a specific DLL from an Excel macro which is detected.

- **Effort:** elementary

</details>

<details>
<summary>DPAPI Domain Backup Key Extraction</summary>

Detects tools extracting LSA secret DPAPI domain backup key from Domain Controllers

- **Effort:** intermediate

</details>

<details>
<summary>Data Compressed With Rar</summary>

An adversary may compress data in order to make it portable and minimize the amount of data sent over the network, this could be done the popular rar command line program.

- **Effort:** master

</details>

<details>
<summary>Data Compressed With Rar With Password</summary>

An adversary may compress data in order to make it portable and minimize the amount of data sent over the network, this could be done the popular rar command line program. This is a more specific one for rar where the arguments allow to encrypt both file data and headers with a given password.

- **Effort:** intermediate

</details>

<details>
<summary>Debugging Software Deactivation</summary>

Deactivation of some debugging softwares using taskkill command. It was observed being used by Ransomware operators.

- **Effort:** elementary

</details>

<details>
<summary>Default Encoding To UTF-8 PowerShell</summary>

Detects PowerShell encoding to UTF-8, which is used by Sliver implants. The command line just sets the default encoding to UTF-8 in PowerShell.

- **Effort:** advanced

</details>

<details>
<summary>Denied Access To Remote Desktop</summary>

Detects when an authenticated user who is not allowed to log on remotely attempts to connect to this computer through Remote Desktop. This event can be generated by attackers when searching for available windows servers in the network. This rule detects only users from external network.

- **Effort:** intermediate

</details>

<details>
<summary>Detect requests to Konni C2 servers</summary>

This rule detects requests to Konni C2 servers. These patterns come from an analysis done in 2022, September.

- **Effort:** elementary

</details>

<details>
<summary>Detection of default Mimikatz banner</summary>

Detection of default Mimikatz banner in powershell events

- **Effort:** intermediate

</details>

<details>
<summary>Disable .NET ETW Through COMPlus_ETWEnabled</summary>

Detects potential adversaries stopping ETW providers recording loaded .NET assemblies. Prerequisites are logging for Registry events or logging command line parameters (both is better). Careful for registry events, if SwiftOnSecurity's SYSMON default configuration is used, you will need to update the configuration to include the .NETFramework registry key path. Same issue with Windows 4657 EventID logging, the registry path must be specified.

- **Effort:** intermediate

</details>

<details>
<summary>Disable Security Events Logging Adding Reg Key MiniNt</summary>

Detects the addition of a key 'MiniNt' to the registry. Upon a reboot, Windows Event Log service will stopped write events.  Prerequisites: Logging for Registry events for this specific registry key is needed in the Sysmon configuration (events 12, 13 and 14).

- **Effort:** master

</details>

<details>
<summary>Disable Task Manager Through Registry Key</summary>

Detects commands used to disable the Windows Task Manager by modifying the proper registry key in order to impair security tools. This technique is used by the Agent Tesla RAT, among others.

- **Effort:** elementary

</details>

<details>
<summary>Disable Windows Defender Credential Guard</summary>

Detects registry keys being changed to disable Windows Defender Credential Guard. The rule requires to log Registry Keys modifications or creations, which can be done using Sysmon Event IDs 12,13 and 14.

- **Effort:** master

</details>

<details>
<summary>Disable Workstation Lock</summary>

Registry change in order to disable the ability to lock the computer by using CTRL+ALT+DELETE or CTRL+L. This registry key does not exist by default. Its creation is suspicious and the value set to "1" means an activation. It has been used by FatalRAT, but other attacker/malware could probably use it. This rule needs Windows Registry changes (add,modification,deletion) logging which can be done through Sysmon Event IDs 12,13,14.

- **Effort:** elementary

</details>

<details>
<summary>Disabled IE Security Features</summary>

Detects from the command lines or the registry, changes that indicate unwanted modifications to registry keys that disable important Internet Explorer security features. This has been used by attackers during Operation Ke3chang.

- **Effort:** advanced

</details>

<details>
<summary>Disabling SmartScreen Via Registry</summary>

Detects when a user disables smartscreen.

- **Effort:** elementary

</details>

<details>
<summary>Discord Suspicious Download</summary>

Discord is a messaging application. It allows users to create their own communities to share messages and attachments. Those attachments have little to no overview and can be downloaded by almost anyone, which has been abused by attackers to host malicious payloads.

- **Effort:** advanced

</details>

<details>
<summary>Discovery Commands Correlation</summary>

Detects some frequent discovery commands used by some ransomware operators.

- **Effort:** intermediate

</details>

<details>
<summary>Dism Disabling Windows Defender</summary>

Detects windows defender disabled by dism.

- **Effort:** advanced

</details>

<details>
<summary>Dllhost Wrong Parent</summary>

Dllhost.exe is a process belonging to Microsoft Windows Operating System. The dllhost.exe file manages DLL based applications. This rule analyse if the parent of this process is a legitimate one or not.

- **Effort:** master

</details>

<details>
<summary>Docker Escape Bind Mount</summary>

Catch Docker escape via mount escape followed by chroot 

- **Effort:** intermediate

</details>

<details>
<summary>Domain Group And Permission Enumeration</summary>

Detects adversaries attempts to find domain-level groups and permission settings. Commands such as net group /domain of the Net utility can list domain-level groups The knowledge of domain-level permission groups can help adversaries determine which groups exist and which users belong to a particular group. Adversaries may use this information to determine which users have elevated permissions, such as domain administrators. Wizard Spider, FIN6, and other groups used net in their campaigns.

- **Effort:** advanced

</details>

<details>
<summary>Domain Trust Created Or Removed</summary>

A trust was created or removed to a domain. An attacker could perform that in order to do lateral movement easily between domains or shutdown the ability of two domains to communicate.

- **Effort:** advanced

</details>

<details>
<summary>Domain Trust Discovery Through LDAP</summary>

Detects attempts to gather information on domain trust relationships that may be used to identify lateral movement opportunities. "trustedDomain" which is detected here is a Microsoft Active Directory ObjectClass Type that represents a domain that is trusted by, or trusting, the local AD DOMAIN. Several tools are using LDAP queries in the end to get the information (DSQuery, sometimes ADFind as well, etc.)

- **Effort:** elementary

</details>

<details>
<summary>Download File On Cloud Storage Through Command Line</summary>

Detects commonly used commands like curl or wget used to download files on a Cloud Storage URL like a Google Drive URL.

- **Effort:** intermediate

</details>

<details>
<summary>Download Files From Non-Legitimate TLDs</summary>

Detects file downloads from non-legitimate TLDs. Additional legitimates TLDs should be filtered according to the business habits.

- **Effort:** master

</details>

<details>
<summary>Download Files From Suspicious TLDs</summary>

Detects download of certain file types from hosts in suspicious TLDs

- **Effort:** master

</details>

<details>
<summary>Dscl Authonly</summary>

Detects the use of the command dscl with authonly used to verify the password of a user and for authentification. An attacker can abuse this command to gain credentials.

- **Effort:** advanced

</details>

<details>
<summary>Dumpert LSASS Process Dumper</summary>

Detects the use of Dumpert process dumper, which dumps the lsass.exe process memory

- **Effort:** elementary

</details>

<details>
<summary>Dynamic DNS Contacted</summary>

Detect communication with dynamic dns domain. This kind of domain is often used by attackers. This rule can trigger false positive in non-controlled environment because dynamic dns is not always malicious.

- **Effort:** master

</details>

<details>
<summary>Dynamic Linker Hijacking From Environment Variable</summary>

LD_PRELOAD and LD_LIBRARY_PATH are environment variables used by the Operating System at the runtime to load shared objects (library.ies) when executing a new process, attacker can overwrite this variable to attempts a privileges escalation.

- **Effort:** master

</details>

<details>
<summary>Dynwrapx Module Loading</summary>

Detects the loading of DynamicWrapperX (Dynwrapx). It is used by some malware in their infection chain and could help to detect its usage from vbs/wscript/cscript scripts. This is based on Microsoft Windows Sysmon events (Event ID 7).

- **Effort:** advanced

</details>

<details>
<summary>ETW Tampering</summary>

Detects a command that clears or disables any ETW Trace log which could indicate a logging evasion

- **Effort:** intermediate

</details>

<details>
<summary>Elevated Msiexec Via Repair Functionality</summary>

Detects when msiexec.exe is used with the repair functionality. The process gains elevated privileges. Attackers can use this to exploit the CVE-2024-38014.

- **Effort:** master

</details>

<details>
<summary>Elevated Shell Launched By Browser</summary>

Detects when openwith.exe is launched with privileges followed by a browser launching an elevated shell. Related to the CVE-2024-38014.

- **Effort:** master

</details>

<details>
<summary>Elise Backdoor</summary>

Detects Elise backdoor activity as used by Lotus Blossom

- **Effort:** elementary

</details>

<details>
<summary>Empire Monkey Activity</summary>

Detects EmpireMonkey APT reported Activity

- **Effort:** elementary

</details>

<details>
<summary>Enable Root Account With Dsenableroot</summary>

Detects when root is enabled. Attackers can use this as a mean of persistence since root is disabled by default.

- **Effort:** elementary

</details>

<details>
<summary>Enabling Restricted Admin Mode</summary>

Detects when the restricted admin mode is enabled.

- **Effort:** elementary

</details>

<details>
<summary>Equation Group DLL_U Load</summary>

Detects a specific tool and export used by EquationGroup

- **Effort:** elementary

</details>

<details>
<summary>Erase Shell History</summary>

Malware and attacker try to reduce their fingerprints on compromised host by deleting shell history.

- **Effort:** advanced

</details>

<details>
<summary>Eventlog Cleared</summary>

Some threat groups tend to delete local EventLogs (Security being the most common one to be deleted) using certain utilities. The EventID 517 is old and 1102 should be used for this instead on newer Windows versions.

- **Effort:** intermediate

</details>

<details>
<summary>Evil Winrm Modules Execution</summary>

This rule detects suspicious PowerShell activity consistent with the Evil-WinRM remote shell being executed via the Windows Remote Management host process

- **Effort:** intermediate

</details>

<details>
<summary>EvilProxy Phishing Domain</summary>

Detects subdomains potentially generated by the EvilProxy adversary-in-the-middle phishing platform. Inspect the other subdomains of the domain to identify the landing page, and determine if the user submitted credentials. This rule has a small percentage of false positives on legitimate domains.

- **Effort:** intermediate

</details>

<details>
<summary>Exchange Mailbox Export</summary>

Detection of a standard Exchange Mailbox export, which stores all mails from a user in a pst file, from command line or PowerShell script.

- **Effort:** intermediate

</details>

<details>
<summary>Exchange Server Spawning Suspicious Processes</summary>

Look for Microsoft Exchange Server’s Unified Messaging service spawning suspicious sub-processes, suggesting exploitation of CVE-2021-26857 vulnerability.

- **Effort:** intermediate

</details>

<details>
<summary>Execution From Suspicious Folder</summary>

Detects a suspicious execution from an uncommon folder

- **Effort:** master

</details>

<details>
<summary>Exfiltration And Tunneling Tools Execution</summary>

Execution of well known tools for data exfiltration and tunneling

- **Effort:** advanced

</details>

<details>
<summary>Exfiltration Domain</summary>

Detects traffic toward a domain flagged as a possible exfiltration vector.

- **Effort:** master

</details>

<details>
<summary>Exfiltration Domain In Command Line</summary>

Detects commands containing a domain linked to http exfiltration.

- **Effort:** intermediate

</details>

<details>
<summary>Exfiltration Via Pscp</summary>

Detects the use of pscp which is a file sharing services.

- **Effort:** advanced

</details>

<details>
<summary>Exploit For CVE-2015-1641</summary>

Detects Winword process starting uncommon sub process MicroScMgmt.exe as used in exploits for CVE-2015-1641

- **Effort:** elementary

</details>

<details>
<summary>Exploit For CVE-2017-0261 Or CVE-2017-0262</summary>

Detects Winword starting uncommon sub process FLTLDR.exe as used in exploits for CVE-2017-0261 and CVE-2017-0262 through command line or PowerShell script. This is a very basic detection method relying on the rare usage of EPS files from Winword.

- **Effort:** advanced

</details>

<details>
<summary>Exploited CVE-2020-10189 Zoho ManageEngine</summary>

Detects the exploitation of Zoho ManageEngine Desktop Central Java Deserialization vulnerability reported as CVE-2020-10189.

- **Effort:** elementary

</details>

<details>
<summary>Exploiting SetupComplete.cmd CVE-2019-1378</summary>

Detects exploitation attempts of privilege escalation vulnerability via SetupComplete.cmd and PartnerSetupComplete.cmd described in CVE-2019-1378.

- **Effort:** intermediate

</details>

<details>
<summary>Explorer Process Executing HTA File</summary>

Detects a suspicious execution of an HTA file by the explorer.exe process. This unusual activity was observed when running IcedID malspam.

- **Effort:** intermediate

</details>

<details>
<summary>External Disk Drive Or USB Storage Device</summary>

Detects external diskdrives or plugged in USB device.

- **Effort:** advanced

</details>

<details>
<summary>FLTMC command usage</summary>

Detects the use of fltmc to list and load/unload a filter driver.

- **Effort:** advanced

</details>

<details>
<summary>Fail2ban Unban IP</summary>

An IP was ubaned by Fail2ban. It could be use to allow malicous traffic.

- **Effort:** advanced

</details>

<details>
<summary>File Or Folder Permissions Modifications</summary>

Adversaries may modify file or directory permissions/attributes to evade access control lists (ACLs) and access protected files.

- **Effort:** master

</details>

<details>
<summary>FlowCloud Malware</summary>

Detects FlowCloud malware from threat group TA410. This requires Windows Event registry logging.

- **Effort:** elementary

</details>

<details>
<summary>FoggyWeb Backdoor DLL Loading</summary>

Detects DLL image load activity as used by the threat group NOBELIUM with the FoggyWeb backdoor loader. The prerequisite is to log Loaded DLLs images, which can be done through the Sysmon Event ID 7 (DLL image loaded by process).

- **Effort:** master

</details>

<details>
<summary>Formbook File Creation DB1</summary>

Detects specific file creation (Users\*\AppData\Local\Temp\DB1) to store data to exfiltrate (Formbook behavior). Logging for Sysmon event 11 is usually used for this detection. 

- **Effort:** intermediate

</details>

<details>
<summary>Formbook Hijacked Process Command</summary>

Detects process hijacked by Formbook malware which executes specific commands to delete the dropper or copy browser credentials to the database before sending them to the C2.

- **Effort:** intermediate

</details>

<details>
<summary>FromBase64String Command Line</summary>

Detects suspicious FromBase64String expressions in command line arguments.

- **Effort:** master

</details>

<details>
<summary>GPO Executable Delivery</summary>

Detects MSI binaries run through GPOs.

- **Effort:** intermediate

</details>

<details>
<summary>Generic Password Discovery</summary>

Detects when the security utility is used to access passwords in a keychain.

- **Effort:** advanced

</details>

<details>
<summary>Generic-reverse-shell-oneliner</summary>

To bypass some security equipement or for a sack of simplicity attackers can open raw reverse shell using shell commands

- **Effort:** intermediate

</details>

<details>
<summary>GitLab CVE-2021-22205</summary>

Detects GitLab vulnerability CVE-2021-22205 exploitation success. It allows an attacker to do some remote code execution with user git. The HTTP return code 422 indicates a successfull exploitation.

- **Effort:** intermediate

</details>

<details>
<summary>Gpresult Usage</summary>

Detects when an account uses gpresult to get information on gpo.

- **Effort:** advanced

</details>

<details>
<summary>Gpscript Suspicious Parent</summary>

Gpscript defines GPO scripts for users and applies them to login / logout sessions. This rule checks if the parent of this process is the supposed one (svchost) or not.

- **Effort:** intermediate

</details>

<details>
<summary>Grabbing Sensitive Hives Via Reg Utility</summary>

Detects dump of SAM, System or Security hives using reg.exe utility. Adversaries may attempt to dump these Windows Registry to retrieve password hashes and access credentials.

- **Effort:** master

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
<summary>HackTools Suspicious Process Names In Command Line</summary>

Detects the default process name of several HackTools and also check in command line. This rule is here for quickwins as it obviously has many blind spots.

- **Effort:** intermediate

</details>

<details>
<summary>HarfangLab EDR Critical Level Rule Detection</summary>

HarfangLab EDR has raised an alert based on a critical level rule (not using hlai engine)

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Critical Threat</summary>

HarfangLab EDR detected a threat with a critical level. This detection by the EDR is based on several detection rules.

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR High Level Rule Detection</summary>

HarfangLab EDR has raised an alert based on a high level rule (not using hlai engine)

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR High Threat</summary>

HarfangLab EDR detected a threat with a high level. This detection by the EDR is based on several detection rules.

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Hlai Engine Detection</summary>

HarfangLab EDR has raised an alert based on its hlai engine

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Low Level Rule Detection</summary>

HarfangLab EDR has raised an alert based on a low level rule (not using hlai engine)

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Low Threat</summary>

HarfangLab EDR detected a threat with a low level. This detection by the EDR is based on several detection rules.

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Medium Level Rule Detection</summary>

HarfangLab EDR has raised an alert based on a medium level rule (not using hlai engine)

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Medium Threat</summary>

HarfangLab EDR detected a threat with a medium level. This detection by the EDR is based on several detection rules.

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Process Execution Blocked (HL-AI engine)</summary>

HarfangLab EDR's machine learning malware detection module (HL-AI) has detected a suspicious binary and blocked its execution. To know more on what caused this alert, you should check the value of the process name and the concerned computer and user.

- **Effort:** master

</details>

<details>
<summary>HarfangLab EDR Suspicious Process Behavior Has Been Detected</summary>

HarfangLab EDR has detected a suspicious process behavior based on its detection rule. Check the rule name and description for more information.

- **Effort:** master

</details>

<details>
<summary>Hiding Files With Attrib.exe</summary>

Detects usage of attrib.exe to hide files from users.

- **Effort:** advanced

</details>

<details>
<summary>High Privileges Network Share Removal</summary>

Detects high privileges shares being deleted with the net share command.

- **Effort:** intermediate

</details>

<details>
<summary>Hijack Legit RDP Session To Move Laterally</summary>

Identifies suspicious file creations in the startup folder of a remote system. An adversary could abuse this to move laterally by dropping a malicious script or executable that will be executed after a reboot or user logon.

- **Effort:** intermediate

</details>

<details>
<summary>ICacls Granting Access To All</summary>

Detects suspicious icacls command granting access to all, used by the ransomware Ryuk to delete every access-based restrictions on files and directories. ICacls is a built-in Windows command to interact with the Discretionary Access Control Lists (DACLs) which can grand adversaries higher permissions on specific files and folders.

- **Effort:** elementary

</details>

<details>
<summary>ISO LNK Infection Chain</summary>

Detection of an ISO (or any other similar archive file) downloaded file, followed by a child-process of explorer, which is characteristic of an infection using an ISO containing an LNK file. For events with `host.name`.

- **Effort:** master

</details>

<details>
<summary>IcedID Execution Using Excel</summary>

Detects Excel spawning a process (rundll32 or wmic) running suspicious command-line. This behaviour could correspond to IcedID activity. 

- **Effort:** elementary

</details>

<details>
<summary>Impacket Addcomputer</summary>

Detects suspicious computer account creation based on impacket default pattern

- **Effort:** intermediate

</details>

<details>
<summary>Impacket Secretsdump.py Tool</summary>

Detects credential dumping via secretdump of impacket suite.

- **Effort:** intermediate

</details>

<details>
<summary>Impacket Wmiexec Module</summary>

Detection of impacket's wmiexec example, used by attackers to execute commands remotely.

- **Effort:** elementary

</details>

<details>
<summary>In-memory PowerShell</summary>

Detects loading of essential DLL used by PowerShell, but not by the process powershell.exe. Detects meterpreter's "load powershell" extension and tool such PowerShDll.

- **Effort:** master

</details>

<details>
<summary>Information Stealer Downloading Legitimate Third-Party DLLs</summary>

Detects operations that involved legitimate third-party DLLs used by information-stealing malware for data collection on the infected host. This detection rule correlates at least 7 events including the following DLLs - freebl3.dll, vcruntime140.dll, msvcp140.dll, nss3.dll, sqlite3.dll, softokn3.dll, mozglue.dll and libcurl.dll. This behaviour matches activities of several widespread stealer like Vidar, Raccoon Stealer v2, Mars Stealer, etc.

- **Effort:** intermediate

</details>

<details>
<summary>Inhibit System Recovery Deleting Backups</summary>

Detects adversaries attempts to delete backups or inhibit system recovery. This rule relies on differents known techniques using Windows events logs from Sysmon (ID 1), and PowerShell (ID 4103, 4104).

- **Effort:** intermediate

</details>

<details>
<summary>Interactive Terminal Spawned via Python</summary>

Identifies when a terminal (tty) is spawned via Python. Attackers may upgrade a simple reverse shell to a fully interactive tty after obtaining initial access to a host.

- **Effort:** advanced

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
<summary>Invoke-TheHash Commandlets</summary>

Detects suspicious Invoke-TheHash PowerShell commandlet used for performing pass the hash WMI and SMB tasks.

- **Effort:** elementary

</details>

<details>
<summary>JS PowerShell Infection Chains</summary>

Detect JS script execution who run a PowerShell download and exec command_line

- **Effort:** intermediate

</details>

<details>
<summary>KeePass Config XML In Command-Line</summary>

Detects a command-line interaction with the KeePass Config XML file. It could be used to retrieve informations or to be abused for persistence.

- **Effort:** intermediate

</details>

<details>
<summary>Kerberos Pre-Auth Disabled in UAC</summary>

The rule identify a change performed on a domain user object that disables Kerberos Pre-Authentication

- **Effort:** elementary

</details>

<details>
<summary>Kernel Module Alteration</summary>

Kernel module installation can be used to configure system settings to automatically execute a program during system boot or logon to maintain persistence or gain higher-level privileges on compromised systems. The prerequisites are to enable monitoring of the finit_module, init_module, delete_module syscalls using Auditbeat.

- **Effort:** advanced

</details>

<details>
<summary>Koadic MSHTML Command</summary>

Detects Koadic payload using MSHTML module

- **Effort:** intermediate

</details>

<details>
<summary>LSASS Access From Non System Account</summary>

Detects LSASS Access from Non System Account (e.g. Mimikatz)

- **Effort:** master

</details>

<details>
<summary>LSASS Memory Dump</summary>

Detects process accessing LSASS memory which is typical for credentials dumping tools. The rule requires Sysmon EventID 10 to work as it is based on the GrantedAccess mask.

- **Effort:** master

</details>

<details>
<summary>LSASS Memory Dump File Creation</summary>

LSASS memory dump creation using operating systems utilities. Procdump will use process name in output file if no name is specified.

- **Effort:** intermediate

</details>

<details>
<summary>LanManServer Registry Modify</summary>

Detects when the LanManServer registry sub-key MaxMpxCt is modified. An attacker can modified this value to increase the maximum number of outstanding client requests supported. 

- **Effort:** elementary

</details>

<details>
<summary>Language Discovery</summary>

Detects when a user makes a query on the language of the system.

- **Effort:** advanced

</details>

<details>
<summary>Lateral Movement Remote Named Pipe</summary>

Detects lateral movement and remote exec using named pipe over network. This requires Windows Security event logging with the File Share enable policy.

- **Effort:** advanced

</details>

<details>
<summary>Lazarus Loaders</summary>

Detects different loaders used by the Lazarus Group APT

- **Effort:** elementary

</details>

<details>
<summary>Legitimate Process Execution From Unusual Folder</summary>

Detects the execution of a legitimate, windows built-in process name from an unusual / suspicious folder. Legitimate folders are c:\windows\system32\, \SystemRoot\system32\, c:\windows\syswow64\ and c:\windows\winsxs\. Many malwares/attackers use legitimate names to masquerade but if they are not Administrator yet, they often can't write file into these legitimate folders.

- **Effort:** advanced

</details>

<details>
<summary>Leviathan Registry Key Activity</summary>

Detects registry key used by Leviathan APT in Malaysian focused campaign.

- **Effort:** elementary

</details>

<details>
<summary>Linux Bash Reverse Shell</summary>

To bypass some security equipement or for a sack of simplicity attackers can open raw reverse shell using shell commands

- **Effort:** intermediate

</details>

<details>
<summary>Linux Masquerading Space After Name</summary>

This detection rule identifies a process created from an executable with a space appended to the end of the name.

- **Effort:** intermediate

</details>

<details>
<summary>Linux Remove Immutable Attribute</summary>

Adversaries may used chattr utility to alter file and folder attributes to control sudden operations like the deletion and modification of files.

- **Effort:** intermediate

</details>

<details>
<summary>Linux Shared Lib Injection Via Ldso Preload</summary>

Detect ld.so.preload modification for shared lib injection, technique used by attackers to load arbitrary code into process

- **Effort:** intermediate

</details>

<details>
<summary>Linux Suspicious Auto-start Desktop Shortcut Execution</summary>

This detection rule identifies a suspicious process start from an graphical env process which may indicate the use of a malicious .desktop shortcut.

- **Effort:** intermediate

</details>

<details>
<summary>Linux Suspicious Nohup Exec</summary>

Detects suspicious usage of nohup which could be leveraged by an attacker to keep a process running or break out from restricted environments

- **Effort:** intermediate

</details>

<details>
<summary>Linux Suspicious Search</summary>

Adversaries may search for private key on compromised systems

- **Effort:** intermediate

</details>

<details>
<summary>Listing Systemd Environment</summary>

Detects a listing of systemd environment variables. This command could be used to do reconnaissance on a compromised host.

- **Effort:** advanced

</details>

<details>
<summary>Load Of dbghelp/dbgcore DLL From Suspicious Process</summary>

Detects the load of dbghelp/dbgcore DLL (used to make memory dumps) by suspicious processes. Many tools import dbghelp.dll and / or dbgcore.dll to use the MiniDumpWriteDump function. As an example, SilentTrynity C2 Framework has a module that leverages this API to dump the contents of Lsass.exe and transfer it over the network back to the attacker's machine. Dumpert from OUTFLANK also uses this.

- **Effort:** advanced

</details>

<details>
<summary>Login Brute-Force Successful On Jumpcloud Portal</summary>

A user has attempted to login several times (brute-force) on Jumpcloud Portal and succeeded to login.

- **Effort:** advanced

</details>

<details>
<summary>Login Brute-Force Successful On SentinelOne EDR Management Console</summary>

A user has attempted to login several times (brute-force) on the SentinelOne EDR Management Console and succeeded to login.

- **Effort:** master

</details>

<details>
<summary>Logon Scripts (UserInitMprLogonScript)</summary>

Detects creation or execution of UserInitMprLogonScript persistence method. The rule requires to log for process command lines and registry creations or update, which can be done using Sysmon Event IDs 1, 12, 13 and 14.

- **Effort:** advanced

</details>

<details>
<summary>Logonui Wrong Parent</summary>

Logonui.exe is a file associated with the Logon user interface. The login user interface is an essential part of the Windows operating system. It doesn't only make it easy for the user to log in to the PC but also determines whether the user has logged in and logged out correctly and makes it easy to switch between users. This rule checks if the parent of this process is a legitimate one or not.

- **Effort:** master

</details>

<details>
<summary>Lsass Access Through WinRM</summary>

Detects the access of LSASS.exe process through Windows Remote Management (WinRM) protocol. This is often done using Invoke-Mimikatz -ComputerName command, which uses PSRemoting and therefore WinRM. However, this is not limited to the Mimikatz threat and can be done by other tools as well. This rule needs Process Access monitoring, which can be done using Sysmon's event ID 10.

- **Effort:** intermediate

</details>

<details>
<summary>Lsass Wrong Parent</summary>

Lsass ensures the identification of users (domain users or local users). Domain users are identified based on information in the Active Directory. Local users are identified based on information from the Security Account Manager (SAM) local database. This rule checks if the parent of this process is a legitimate one or not.

- **Effort:** master

</details>

<details>
<summary>MMC Spawning Windows Shell</summary>

Detects a Windows command line executable started from MMC process

- **Effort:** master

</details>

<details>
<summary>MMC20 Lateral Movement</summary>

Detects MMC20.Application Lateral Movement; specifically looks for the spawning of the parent MMC.exe with a command line of "-Embedding" as a child of svchost.exe.

- **Effort:** intermediate

</details>

<details>
<summary>MOFComp Execution</summary>

Detects rare usage of the Managed Object Format (MOF) compiler on Microsoft Windows. This could be abused by some attackers to load WMI classes.

- **Effort:** intermediate

</details>

<details>
<summary>MS Office Product Spawning Exe in User Dir</summary>

Detects an executable in the users directory started from Microsoft Word, Excel, Powerpoint, Publisher or Visio. This is a common technique used by attackers with documents embedding macros. It requires Windows command line logging events.

- **Effort:** master

</details>

<details>
<summary>MSBuild Abuse</summary>

Detection of MSBuild uses by attackers to infect an host. Focuses on XML compilation which is a Metasploit payload.

- **Effort:** intermediate

</details>

<details>
<summary>Malicious Browser Extensions</summary>

Detects browser extensions being loaded with the --load-extension and -base-url options, which works on Chromium-based browsers. We are looking for potentially malicious browser extensions. These extensions can get access to informations.

- **Effort:** advanced

</details>

<details>
<summary>Malicious Named Pipe</summary>

Detects the creation of a named pipe used by known malware. Prerequisites are logging for PipeEvents in Sysmon config (Event ID 17 and 18).

- **Effort:** intermediate

</details>

<details>
<summary>Malicious PowerShell Keywords</summary>

Detects keywords from well-known PowerShell exploitation frameworks

- **Effort:** advanced

</details>

<details>
<summary>Malicious Service Installations</summary>

Generic and known malicious service installation that appear in cases of lateral movement, credential dumping and other suspicious activity. It detects the use of PAExec, Wannacry commonly used malicious service, APT29 known malicious service name and net user service file name which is known as a sign of persistence.

- **Effort:** elementary

</details>

<details>
<summary>Malspam Execution Registering Malicious DLL</summary>

Detects the creation of a file in the C:\Datop folder, or DLL registering a file in the C:\Datop folder. Files located in the Datop folder are very characteristic of malspam execution related to Qakbot or SquirrelWaffle. Prerequisites are Logging for File Creation events, which can be done in the Sysmon configuration (events 11), for the first part of the pattern (TargetFilename).

- **Effort:** elementary

</details>

<details>
<summary>Malware Persistence Registry Key</summary>

Detects registry key used by several malware, especially Formbook spyware in two ways, either the Sysmon registry events, or the commands line.

- **Effort:** master

</details>

<details>
<summary>MalwareBytes Uninstallation</summary>

Detects command line being used by attackers to uninstall Malwarebytes.

- **Effort:** intermediate

</details>

<details>
<summary>Mass User And Computer Account Deleted</summary>

Detects when mutiple user and computer accounts are deleted in a short time.

- **Effort:** master

</details>

<details>
<summary>MavInject Process Injection</summary>

Detects process injection using the signed Windows tool Mavinject32.exe (which is a LOLBAS)

- **Effort:** intermediate

</details>

<details>
<summary>Metasploit PSExec Service Creation</summary>

Detects Metasploit service creation when using the PSExec module. The ImagePath here is usually a malicious command line using powershell.exe and/or cmd.exe.

- **Effort:** advanced

</details>

<details>
<summary>Meterpreter or Cobalt Strike Getsystem Service Installation</summary>

Detects the use of getsystem Meterpreter/Cobalt Strike command by detecting some of the techniques being used (technique 1,2 and 5).

- **Effort:** elementary

</details>

<details>
<summary>Microsoft Defender Antivirus Configuration Changed</summary>

Detects when an feature configuration change is made to Microsoft Windows Defender (enabling or disabling real-time protection, etc.)

- **Effort:** master

</details>

<details>
<summary>Microsoft Defender Antivirus Disable Scheduled Tasks</summary>

The rule detects attempts to deactivate/disable Windows Defender scheduled tasks via command line or PowerShell scripts.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Defender Antivirus Disable SecurityHealth</summary>

The rule detects attempts to deactivate/disable Windows Defender SecurityHealth through command line, PowerShell scripts, and registry. To fully use this rule Windows Registry logging is recommended.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Defender Antivirus Disable Services</summary>

The rule detects attempts to deactivate/disable Windows Defender through command line and registry.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Defender Antivirus Disable Using Registry</summary>

The rule detects attempts to deactivate/disable Microsoft Defender Antivirus using registry modification via command line or PowerShell scripts.

- **Effort:** master

</details>

<details>
<summary>Microsoft Defender Antivirus Disabled Base64 Encoded</summary>

Detects attempts to deactivate/disable Windows Defender through base64 encoded PowerShell command line or scripts.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Defender Antivirus Exclusion Configuration</summary>

Detects when an exclusion configuration change is made to Microsoft Windows Defender (adding either a path or process bypass)

- **Effort:** master

</details>

<details>
<summary>Microsoft Defender Antivirus History Deleted</summary>

Windows Defender history has been deleted. Could be an attempt by an attacker to remove its traces.

- **Effort:** master

</details>

<details>
<summary>Microsoft Defender Antivirus History Directory Deleted</summary>

Windows Defender history directory has been deleted. This could be an attempt by an attacker to remove its traces.

- **Effort:** elementary

</details>

<details>
<summary>Microsoft Defender Antivirus Restoration Abuse</summary>

The rule detects attempts to abuse Windows Defender file restoration tool. The Windows Defender process is allowed to write files in its own protected directory. This functionality can be used by a threat actor to overwrite Windows Defender files in order to prevent it from running correctly or use Windows Defender to execute a malicious DLL.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Defender Antivirus Set-MpPreference Base64 Encoded</summary>

Detects changes of preferences for Windows Defender through command line or PowerShell scripts. Configure Windows Defender using base64-encoded commands is suspicious and could be related to malicious activities.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Defender Antivirus Signatures Removed With MpCmdRun</summary>

Detects attempts to remove Windows Defender Signatures using MpCmdRun legitimate Windows Defender executable. No signatures mean Windows Defender will be less effective (or completely useless depending on the option used).

- **Effort:** elementary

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
<summary>Microsoft Exchange PowerShell Snap-Ins To Export Exchange Mailbox Data</summary>

Detects PowerShell SnapIn command line or PowerShell script, often used with Get-Mailbox to export Exchange mailbox data.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Exchange Server Creating Unusual Files</summary>

Look for Microsoft Exchange Server’s Unified Messaging service creating non-standard content on disk, which could indicate web shells or other malicious content, suggesting exploitation of CVE-2021-26858 vulnerability

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft IIS Module Installation</summary>

Detects the installation of a new IIS module from the command line. It can used used to backdoor an IIS/OWA/Sharepoint server.

- **Effort:** advanced

</details>

<details>
<summary>Microsoft Malware Protection Engine Crash</summary>

Detects a crash of the Microsoft Malware Protection Engine process (MsMpEng.exe), which is suspicious and could be related to an attacker disabling the Windows protection.

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Office Creating Suspicious File</summary>

Detects Microsoft Office process (word, excel, powerpoint) creating a suspicious file which corresponds to a script or an executable. This behavior highly corresponds to an executed macro which loads an installation script or a malware payload. The rule requires to log for File Creations to work properly, which can be done through Sysmon Event ID 11.

- **Effort:** master

</details>

<details>
<summary>Microsoft Office Macro Security Registry Modifications</summary>

Detects registry changes allowing an attacker to make Microsoft Office products runs Macros without warning. Events are collected either from ETW/Sysmon/EDR depending of the integration.

- **Effort:** master

</details>

<details>
<summary>Microsoft Office Product Spawning Windows Shell</summary>

Detects a Windows command or scripting interpreter executable started from Microsoft Word, Excel, Powerpoint, Publisher and Visio. This typically indicates the parent process launched a malicious macro, or run an exploit. This infection vector is very common and could lead to the deployment of harmful malware.

- **Effort:** master

</details>

<details>
<summary>Microsoft Office Spawning Script</summary>

Detects Microsoft Office process (word, excel, powerpoint) spawning wscript.exe or cscript.exe. This typically indicates the parent process launched a malicious macro, or run an exploit. This infection vector is very common and could lead to the deployment of harmful malware. 

- **Effort:** intermediate

</details>

<details>
<summary>Microsoft Office Startup Add-In</summary>

Detects add-ins that load when Microsoft Word or Excel starts (.wll/.xll are simply .dll fit for Word or Excel). The rule requires File Creation logging to work, which can be done using Sysmon Event ID 11.

- **Effort:** elementary

</details>

<details>
<summary>Microsoft Windows Active Directory Module Commandlets</summary>

Detects use of commandlets linked to the AD Module.

- **Effort:** advanced

</details>

<details>
<summary>Mimikatz Basic Commands</summary>

Detects Mimikatz most popular commands. 

- **Effort:** elementary

</details>

<details>
<summary>Mimikatz LSASS Memory Access</summary>

Detection of in-memory Mimikatz by focusing on processes opening the Local Security Authority (Lsass.exe) process and reading the memory contents of it. This probably means that Mimikatz has been executed on the host, meaning the attacker already has high privileges and is looking to dump credentials, most likely for lateral movement or privilege escalation purposes. The rule requires Sysmon EventID 10 to work as it is based on the GrantedAccess mask.

- **Effort:** advanced

</details>

<details>
<summary>Msdt (Follina) File Browse Process Execution</summary>

Detects various Follina vulnerability exploitation techniques. This is based on the Compatability Troubleshooter which is abused to do code execution.

- **Effort:** elementary

</details>

<details>
<summary>Mshta Command From A Scheduled Task</summary>

Detects when an attacker leverage the Microsoft Windows Scheduled task feature to run the mshta.exe process. This is a common usage of a living-off-the-land binary, frequently abused for malicous purposes and not common nowadays in IT administration.

- **Effort:** intermediate

</details>

<details>
<summary>Mshta JavaScript Execution</summary>

Identifies suspicious mshta.exe commands that execute JavaScript supplied as a command line argument.

- **Effort:** elementary

</details>

<details>
<summary>Mshta Suspicious Child Process</summary>

Detects the use of various web request methods executed remotely via Windows PowerShell

- **Effort:** intermediate

</details>

<details>
<summary>Mustang Panda Dropper</summary>

Detects specific process parameters as used by Mustang Panda droppers

- **Effort:** elementary

</details>

<details>
<summary>NTDS.dit File In Suspicious Directory</summary>

The file NTDS.dit is supposed to be located mainly in C:\Windows\NTDS. The rule checks whether the file is in a legitimate directory or not (through file creation events). This is usually really suspicious and could indicate an attacker trying copy the file to then look for users password hashes.

- **Effort:** advanced

</details>

<details>
<summary>NTDS.dit File Interaction Through Command Line</summary>

Detects interaction with the file NTDS.dit through command line. This is usually really suspicious and could indicate an attacker trying copy the file to then look for users password hashes.

- **Effort:** intermediate

</details>

<details>
<summary>Narrator Feedback-Hub Persistence</summary>

The Windows 10 Narrator's Feedback-Hub registry key has been modified which could be done by an attacker for persistence purposes. Prerequisites are logging for Registry events in the Sysmon configuration (events 12 and 13). Careful since the SwiftOnSecurity Sysmon's configuration needs to be changed to log for this specifically.

- **Effort:** master

</details>

<details>
<summary>Net.exe User Account Creation</summary>

Identifies creation of local users via the net.exe command

- **Effort:** master

</details>

<details>
<summary>NetNTLM Downgrade Attack</summary>

Detects changes in Windows Registry key (LMCompatibilityLevel, NTLMMinClientSec or RestrictSendingNTLMTraffic) which can lead to NetNTLM downgrade attack. The rule requires to log registry keys creation or update, it can be done using Sysmon's Event ID 12,13 and 14.

- **Effort:** intermediate

</details>

<details>
<summary>NetSh Used To Disable Windows Firewall</summary>

Detects NetSh commands used to disable the Windows Firewall

- **Effort:** advanced

</details>

<details>
<summary>Netscan Share Access Artefact</summary>

Detects netscan artefact on windows network share - indicate network share discovery.

- **Effort:** intermediate

</details>

<details>
<summary>Netsh Allow Command</summary>

Netsh command line to allow a program to pass through firewall.

- **Effort:** advanced

</details>

<details>
<summary>Netsh Allowed Python Program</summary>

Detects netsh command that performs modification on Firewall rules to allow the program python.exe. This activity is most likely related to the deployment of a Python server or an application that needs to communicate over a network. Threat actors could use it for data extraction, hosting a webshell or else.

- **Effort:** intermediate

</details>

<details>
<summary>Netsh Port Forwarding</summary>

Detects netsh commands that enable a port forwarding between to hosts. This can be used by attackers to tunnel RDP or SMB shares for example.

- **Effort:** intermediate

</details>

<details>
<summary>Netsh Port Opening</summary>

Detects netsh commands that opens a specific port. Can be used by malware or attackers for lateralisation/exfiltration (e.g. SMB/RDP opening).

- **Effort:** master

</details>

<details>
<summary>Netsh Program Allowed With Suspicious Location</summary>

Detects Netsh commands that allow a suspcious application location on Windows Firewall, seen on kasidet worm. Last part of the existing rule (commandline startwith) was not added to this rule because it is not relevant.

- **Effort:** advanced

</details>

<details>
<summary>Netsh RDP Port Forwarding</summary>

Detects netsh commands that configure a port forwarding of port 3389 used for RDP. This is commonly used by attackers during lateralization on windows environments.

- **Effort:** elementary

</details>

<details>
<summary>Netsh RDP Port Opening</summary>

Detects netsh commands that opens the port 3389 used for RDP, used in Sarwent Malware.

- **Effort:** intermediate

</details>

<details>
<summary>Network Connection Via Certutil</summary>

Identifies certutil.exe making a network connection. Adversaries could abuse certutil.exe to download a certificate, or malware, from a remote URL.

- **Effort:** intermediate

</details>

<details>
<summary>Network Scanning and Discovery</summary>

Tools and command lines used for network discovery from current system

- **Effort:** advanced

</details>

<details>
<summary>Network Share Discovery</summary>

Adversaries may look for folders and drives shared on remote systems as a means of identifying sources of information to gather as a precursor for Collection and to identify potential systems of interest for Lateral Movement. Networks often contain shared network drives and folders that enable users to access file directories on various systems across a network. File sharing over a Windows network occurs over the SMB protocol. This technique is frequently leveraged by threat actors such as APT32, APT41, Wizard Spider. But also, through the use of some malware such as Cobalt Strike, Empire, PlugX and Ramsay.

- **Effort:** master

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
<summary>New DLL Added To AppCertDlls Registry Key</summary>

Dynamic-link libraries (DLLs) that are specified in the AppCertDLLs value in the Registry key can be abused to obtain persistence and privilege escalation by causing a malicious DLL to be loaded and run in the context of separate processes on the computer. Logging for Registry events is needed in the Sysmon configuration (events 12 and 13).

- **Effort:** intermediate

</details>

<details>
<summary>New Or Renamed User Account With '$' In Attribute 'SamAccountName'</summary>

Detects possible bypass EDR and SIEM via abnormal user account name.

- **Effort:** intermediate

</details>

<details>
<summary>New Service Creation</summary>

Detects creation of a new service from command line

- **Effort:** advanced

</details>

<details>
<summary>Ngrok Process Execution</summary>

Detects possible Ngrok execution, which can be used by attacker for RDP tunneling.

- **Effort:** intermediate

</details>

<details>
<summary>Nimbo-C2 User Agent</summary>

Nimbo-C2 Uses an unusual User-Agent format in its implants.

- **Effort:** intermediate

</details>

<details>
<summary>NjRat Registry Changes</summary>

Detects changes for the RUN registry key which happen when a victim is infected by NjRAT. Please note that even if NjRat is well-known for the behavior the rule catches, the rule is a bit larger and could catch other malwares.

- **Effort:** master

</details>

<details>
<summary>Njrat Registry Values</summary>

Detects specifis registry values that are related to njRat usage.

- **Effort:** intermediate

</details>

<details>
<summary>NlTest Usage</summary>

Detects attempts to gather information on domain trust relationships that may be used to identify lateral movement opportunities. These command lines were observed in numerous attacks, but also sometimes from legitimate administrators for debugging purposes. The rule does not cover very basics commands but rather the ones that are interesting for attackers to gather information on a domain.

- **Effort:** advanced

</details>

<details>
<summary>Non-Legitimate Executable Using AcceptEula Parameter</summary>

Detects accepteula in command line with non-legitimate executable name. Some attackers are masquerading SysInternals tools with decoy names to prevent detection.

- **Effort:** advanced

</details>

<details>
<summary>Ntfsinfo Usage</summary>

Detects when the command ntfsinfo is used. An attacker can access to information on the volume from NTFS and have a directory dump of NTFS files.

- **Effort:** advanced

</details>

<details>
<summary>OceanLotus Registry Activity</summary>

Detects registry keys created in OceanLotus (also known as APT32) attack. Logging for Registry events is needed in the Sysmon configuration (events 12 and 13).

- **Effort:** intermediate

</details>

<details>
<summary>Office Application Startup Office Test</summary>

Detects the addition of office test registry that allows a user to specify an arbitrary DLL that will be executed everytime an Office application is started. An adversaries may abuse the Microsoft Office "Office Test" Registry key to obtain persistence on a compromised system.

- **Effort:** elementary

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
<summary>Openfiles Usage</summary>

Detects when the command openfiles, to get information on files opened remotely, is used.

- **Effort:** advanced

</details>

<details>
<summary>Opening Of a Password File</summary>

Command line detection of common office software opening some password related file. It could be a security breach if an unauthorized user access it.

- **Effort:** master

</details>

<details>
<summary>Outlook Registry Access</summary>

Detection of accesses to Microsoft Outlook registry hive, which might contain sensitive information.

- **Effort:** master

</details>

<details>
<summary>Package Manager Alteration</summary>

Package manager (eg: apt, yum) can be altered to install malicious software. To ensure full performance on this rule, `auditbeat` intake must be configure with the module `file_integrity` containing path mentionned in the pattern.

- **Effort:** advanced

</details>

<details>
<summary>Pandemic Windows Implant</summary>

Detects Pandemic Windows Implant through registry keys or specific command lines. Prerequisites: Logging for Registry events is needed, which can be done in the Sysmon configuration (events 12 and 13).

- **Effort:** master

</details>

<details>
<summary>Password Change On Directory Service Restore Mode (DSRM) Account</summary>

The Directory Service Restore Mode (DSRM) account is a local administrator account on Domain Controllers. Attackers may change the password to gain persistence.

- **Effort:** intermediate

</details>

<details>
<summary>Password Dumper Activity On LSASS</summary>

Detects process handle on LSASS process with certain access mask and object type SAM_DOMAIN

- **Effort:** intermediate

</details>

<details>
<summary>PasswordDump SecurityXploded Tool</summary>

Detects the execution of the PasswordDump SecurityXploded Tool

- **Effort:** elementary

</details>

<details>
<summary>Permission Discovery Via Wmic</summary>

Detects discovery of permission on local groups via the tool wmic.

- **Effort:** advanced

</details>

<details>
<summary>Phorpiex DriveMgr Command</summary>

Detects specific command used by the Phorpiex botnet to execute a copy of the loader during its self-spreading stage. As described by Microsoft, this behavior is unique and easily identifiable due to the use of folders named with underscores "__" and the PE name "DriveMgr.exe".

- **Effort:** elementary

</details>

<details>
<summary>Phorpiex Process Masquerading</summary>

Detects specific process executable path used by the Phorpiex botnet to masquerade its system process network activity. It looks for a pattern of a system process executable name that is not legitimate and running from a folder that is created via a random algorithm 13-15 numbers long.

- **Effort:** elementary

</details>

<details>
<summary>Phosphorus (APT35) Exchange Discovery</summary>

According to the Miscosoft's report, the group Phosphorus (part of APT35) uses a specific PowerShell command to collect information about its the environment of compromised Microsoft Exchange servers. The command is the following: Get-Recipient | Select Name -ExpandProperty EmailAddresses -first 1 | Select SmtpAddress |  ft -hidetableheaders

- **Effort:** elementary

</details>

<details>
<summary>Phosphorus Domain Controller Discovery</summary>

According to the Miscosoft's report, the group Phosphorus (part of APT35) uses a specific PowerShell command to collect information about the Domain Controller. The command is the following: "powershell.exe" /c Get-WMIObject Win32_NTDomain | findstr DomainController

- **Effort:** intermediate

</details>

<details>
<summary>Possible Malicious File Double Extension</summary>

Detects request to potential malicious file with double extension

- **Effort:** elementary

</details>

<details>
<summary>Possible Replay Attack</summary>

This event can be a sign of Kerberos replay attack or, among other things, network device configuration or routing problems.

- **Effort:** master

</details>

<details>
<summary>Possible RottenPotato Attack</summary>

Detects logon events that have characteristics of events generated during an attack leveraging RottenPotato.

- **Effort:** intermediate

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
<summary>Potential DNS Tunnel</summary>

Detects domain name which is longer than 62 characters. Long domain names are distinctive of DNS tunnels.

- **Effort:** advanced

</details>

<details>
<summary>Potential Lemon Duck User-Agent</summary>

Detects LemonDuck user agent. The format used two sets of alphabetical characters separated by dashes, for example "User-Agent: Lemon-Duck-[A-Z]-[A-Z]".

- **Effort:** elementary

</details>

<details>
<summary>Potential Persistence Via Outlook LoadMacroProviderOnBoot Setting</summary>

Detects the modification of Outlook setting "LoadMacroProviderOnBoot" which if enabled allows the automatic loading of any configured VBA project/module. Logging for Registry events is needed, it can be done in the Sysmon configuration (events 12 and 13).

- **Effort:** master

</details>

<details>
<summary>Potential RDP Connection To Non-Domain Host</summary>

Detects logons using NTLM to hosts that are potentially not part of the domain using RDP (TermSrv). Event ID 8001 corresponds to outgoing NTLM authentication traffic and TermSrv stands for RDP Terminal Services Server. Check if the contacted host is legitimate. To use this detection rule, enable logging of outbound NTLM authentications on all domain controllers, using the following Group Policy (GPO) - Computer Configuration > Policies > Windows Settings > Security Settings > Local Policies > Security Options > Network security: Restrict NTLM: Outgoing NTLM traffic to remote servers -> Define this policy setting: Audit all.

- **Effort:** master

</details>

<details>
<summary>Potential macOS SSH Brute Force Detected</summary>

Detects a potential ssh bruteforce to gain access to accounts.

- **Effort:** advanced

</details>

<details>
<summary>PowerCat Function Loading</summary>

Detect a basic execution of PowerCat. PowerCat is a PowerShell function allowing to do basic connections, file transfer, shells, relays, generate payloads.

- **Effort:** intermediate

</details>

<details>
<summary>PowerShell AMSI Deactivation Bypass Using .NET Reflection</summary>

Detects Request to amsiInitFailed that can be used to disable AMSI (Antimalware Scan Interface) Scanning. More information about Antimalware Scan Interface https://docs.microsoft.com/en-us/windows/win32/amsi/antimalware-scan-interface-portal.

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Commands Invocation</summary>

Detects the execution to invoke a powershell command. This was used in an intrusion using Gootloader to access Mimikatz.

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Credential Prompt</summary>

Detects PowerShell calling a credential prompt (using PromptForCredential), like $Credential = $host.ui.PromptForCredential("Need credentials", "Please enter your user name and password.", "", "NetBiosUserName"). The same result can be obtained by using the Get-Credential function but detecting it will trigger a lot of FP.

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Data Compressed</summary>

Detects data compression through a PowerShell command (could be used by an adversary for exfiltration).

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Downgrade Attack</summary>

Detects PowerShell downgrade attack by comparing the host versions with the actually used engine version 2.0

- **Effort:** elementary

</details>

<details>
<summary>PowerShell Download From URL</summary>

Detects a Powershell process that contains download commands in its command line string.

- **Effort:** advanced

</details>

<details>
<summary>PowerShell EncodedCommand</summary>

Detects popular file extensions in commands obfuscated in base64 run through the EncodedCommand option.

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Execution Via Rundll32</summary>

Detects PowerShell Strings applied to rundll as seen in PowerShdll.dll Rule modified

- **Effort:** intermediate

</details>

<details>
<summary>PowerShell Invoke Expression With Registry</summary>

Detects keywords from well-known PowerShell techniques to get registry key values

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Invoke-Obfuscation Obfuscated IEX Invocation</summary>

Detects all variations of obfuscated powershell IEX invocation code generated by Invoke-Obfuscation framework

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Malicious Nishang PowerShell Commandlets</summary>

Detects Commandlet names and arguments from the Nishang exploitation framework.

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Malicious PowerShell Commandlets</summary>

Detects Commandlet names from well-known PowerShell exploitation frameworks (PowerSploit...).

- **Effort:** master

</details>

<details>
<summary>PowerShell NTFS Alternate Data Stream</summary>

Detects writing data into NTFS alternate data streams from PowerShell. Needs Script Block Logging (Event ID 4104)

- **Effort:** advanced

</details>

<details>
<summary>PowerShell Suspicious Context Changes</summary>

Detects some PowerShell context changes that could be used to create an interactive shell and bypass some security measures in terms of logging and execution.

- **Effort:** advanced

</details>

<details>
<summary>PowerView commandlets 1</summary>

Detects PowerView commandlets which perform network and Windows domain enumeration and exploitation. It provides replaces for almost all Windows net commands, letting you query users, machines, domain controllers, user descriptions, share, sessions, and more.

- **Effort:** advanced

</details>

<details>
<summary>PowerView commandlets 2</summary>

Detects PowerView commandlets which perform network and Windows domain enumeration and exploitation. It provides replaces for almost all Windows net commands, letting you query users, machines, domain controllers, user descriptions, share, sessions, and more.

- **Effort:** master

</details>

<details>
<summary>Powershell AMSI Bypass</summary>

This rule aims to detect attempts to bypass AMSI in powershell using specific techniques.

- **Effort:** advanced

</details>

<details>
<summary>Powershell Suspicious Startup Shortcut Persistence</summary>

Detects Powershell writing Startup shortcuts for persistence.

- **Effort:** master

</details>

<details>
<summary>Powershell UploadString Function</summary>

Powershell's `uploadXXX` functions are a category of methods which can be used to exfiltrate data through native means on a Windows host.

- **Effort:** advanced

</details>

<details>
<summary>Powershell Web Request</summary>

Detects the use of various web request methods executed remotely via Windows PowerShell.

- **Effort:** master

</details>

<details>
<summary>Powershell Web Request And Windows Script</summary>

Detects the use of PowerShell web request method combined with Windows Script utilities. This has been observed being used by some malware loaders.

- **Effort:** intermediate

</details>

<details>
<summary>Powershell Winlogon Helper DLL</summary>

Detects modifications to the Winlogon Registry keys, which may cause Winlogon to load and execute malicious DLLs and/or executables.

- **Effort:** master

</details>

<details>
<summary>Privilege Escalation Awesome Scripts (PEAS)</summary>

Detect PEAS privileges escalation scripts and binaries

- **Effort:** elementary

</details>

<details>
<summary>Privileged AD Builtin Group Modified</summary>

Detects changes to privileged AD builtin groups in Active Directory that could indicate malicious or unexpected administrative activity. This detection rule detects changes on specific groups that are Administrators (S-1-5-*-500), Domain Admins (S-1-5-*-512), Enterprise Admins (S-1-5-*-519), Schema Admins (S-1-5-*-518), Account Operators (S-1-5-32-548) and Backup Operators (S-1-5-32-551).

- **Effort:** master

</details>

<details>
<summary>Process Herpaderping</summary>

Detection of process herpaderping using Sysmon Event ID 25. It detects that an image has been locked for access. Several processes have been excluded to avoid FPs.

- **Effort:** master

</details>

<details>
<summary>Process Hollowing Detection</summary>

Detection of process hollowing using Sysmon Event ID 25. It detects that an image has been replaced in a process memory.

- **Effort:** master

</details>

<details>
<summary>Process Memory Dump Using Comsvcs</summary>

Detects the use of comsvcs in command line to dump a specific process memory. This technique is used by attackers for privilege escalation and pivot.

- **Effort:** intermediate

</details>

<details>
<summary>Process Memory Dump Using Createdump</summary>

Detects the use of createdump.exe in command line to dump the memory of a process. This technique is used by attackers for privilege escalation and pivot.

- **Effort:** elementary

</details>

<details>
<summary>Process Memory Dump Using Rdrleakdiag</summary>

Detects the use of rdrleakdiag.exe in command line to dump the memory of a process. This technique is used by attackers for privilege escalation and pivot.

- **Effort:** elementary

</details>

<details>
<summary>Process Trace Alteration</summary>

PTrace syscall provides a means by which one process ("tracer") may observe and control the execution of another process ("tracee") and examine and change the tracee's memory and registers. Attacker might want to abuse ptrace functionnality to analyse memory process. It requires to be admin or set ptrace_scope to 0 to allow all user to trace any process.

- **Effort:** advanced

</details>

<details>
<summary>Protected Storage Service Access</summary>

Detects access to a protected_storage service over the network. It could identify potential abuse of DPAPI to extract domain backup keys from Domain Controllers.

- **Effort:** master

</details>

<details>
<summary>ProxyShell Microsoft Exchange Suspicious Paths</summary>

Detects suspicious calls to Microsoft Exchange resources, in locations related to webshells observed in campaigns using this vulnerability.

- **Effort:** elementary

</details>

<details>
<summary>PsExec Process</summary>

Detects PsExec execution, command line which contains pstools or installation of the PsExec service. PsExec is a SysInternals which can be used to execute a program on another computer. The tool is as much used by attackers as by administrators. 

- **Effort:** advanced

</details>

<details>
<summary>Putty Sessions Listing</summary>

Detects attempts to list Putty sessions through registry. To fully work, this rule requires to log registry accesses, which can be done with the Windows Event ID 4656 or 4663 but for that specific configuration is needed.

- **Effort:** master

</details>

<details>
<summary>Python Exfiltration Tools</summary>

Python has some built-in modules or library that could be installed and later be used as exflitration tool by an attacker

- **Effort:** advanced

</details>

<details>
<summary>Python HTTP Server</summary>

Detects command used to start a Simple HTTP server in Python. Threat actors could use it for data extraction, hosting a webshell or else.

- **Effort:** intermediate

</details>

<details>
<summary>Python Offensive Tools and Packages</summary>

Track installation and usage of offensive python packages and project that are used for lateral movement.

- **Effort:** master

</details>

<details>
<summary>Python Opening Ports</summary>

Detects when the Windows Filtering Platform has permitted Python.exe to listen on a port for incoming connections. This activity is most likely related to the deployment of a Python server or an application that needs to communicate over a network. Threat actors could use it for data extraction, hosting a webshell or else. 

- **Effort:** advanced

</details>

<details>
<summary>QakBot Process Creation</summary>

Detects QakBot like process executions

- **Effort:** intermediate

</details>

<details>
<summary>Qakbot Persistence Using Schtasks</summary>

Detects possible Qakbot persistence using schtasks.

- **Effort:** intermediate

</details>

<details>
<summary>RDP Configuration File From Mail Process</summary>

Detects RDP configuration file being created or executed by a Mail-related process like Outlook. RDP configuration file will allow, when opened, an user to connect to the configured server easily. Attackers use this to trick victims in order to get a shared drive and potentially retrieve the data from that drive, but also drop a malicious file on the drive to establish persistence. Using RDP can also expose the victim's credential and clipboard data on some cases.

- **Effort:** advanced

</details>

<details>
<summary>RDP Login From Localhost</summary>

Detects RDP login from localhost source address, which may be a tunnelled login to bypass network restrictions.

- **Effort:** advanced

</details>

<details>
<summary>RDP Port Change Using Powershell</summary>

Detects RDP port configuration change using a PowerShell command such as 'Set-ItemProperty -Path "HKLM:\System\CurrentControlSet\Control\Terminal Server\WinStations\RDP-Tcp" -Name PortNumber -Value XXX Restart-Service termservice -force'. Threat actors can change RDP to another port to bypass protections, avoid detection based on the port, or to take full control of the system. 

- **Effort:** intermediate

</details>

<details>
<summary>RDP Sensitive Settings Changed</summary>

Detects changes to RDP terminal service sensitive settings. Logging for registry events is needed in the Sysmon configuration (events 12 and 13).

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
<summary>RUN Registry Key Created From Suspicious Folder</summary>

Detects the suspicious RUN keys created by software located in Download or temporary Outlook/Internet Explorer directories. Prerequisites are logging for Registry events, which can be done with Sysmon (events 12 and 13).

- **Effort:** advanced

</details>

<details>
<summary>Raccine Uninstall</summary>

Detects commands that indicate a Raccine removal from an end system. Raccine is a free ransomware protection tool.

- **Effort:** elementary

</details>

<details>
<summary>Raccoon Stealer 2.0 Legitimate Third-Party DLL Download URL</summary>

Detects Raccoon Stealer 2.0 malware downloading legitimate third-party DLLs from its C2 server. These legitimate DLLs are used by the information stealer to collect data on the compromised hosts.

- **Effort:** elementary

</details>

<details>
<summary>Rare Logonui Child Found</summary>

Logonui.exe is a file associated with the Logon user interface. The login user interface is an essential part of the Windows operating system. It not only makes it easy for the user to log in to the PC but also determines whether the user has logged in and logged out correctly and makes it easy to switch between users. This process could create a child process but it is very rare and could be a signal of some process injection.

- **Effort:** advanced

</details>

<details>
<summary>Rare Lsass Child Found</summary>

Lsass ensures the identification of users (domain users or local users). Domain users are identified based on information in the Active Directory. Local users are identified based on information from the Security Account Manager (SAM) local database. This process should not create a child process or it is very rare.

- **Effort:** intermediate

</details>

<details>
<summary>Rclone Process</summary>

Detects Rclone executable or Rclone execution by using the process name, the execution through a command obfuscated or not.

- **Effort:** advanced

</details>

<details>
<summary>Rebooting</summary>

Detects when forcing a computer to shutdown.

- **Effort:** master

</details>

<details>
<summary>Reconnaissance Commands Activities</summary>

Based on Cynet, Microsoft and Kaspersky analysis of Qakbot, this rule tries to detect some discovery TTPs.

- **Effort:** intermediate

</details>

<details>
<summary>RedMimicry Winnti Playbook Dropped File</summary>

Detects actions caused by the RedMimicry Winnti playbook

- **Effort:** elementary

</details>

<details>
<summary>RedMimicry Winnti Playbook Registry Manipulation</summary>

Detects actions caused by the RedMimicry Winnti playbook. Logging for Registry events is needed in the Sysmon configuration (events 12 and 13).

- **Effort:** elementary

</details>

<details>
<summary>Registry Checked For Lanmanserver DisableCompression Parameter</summary>

Detects registry access for Lanmanserver\Parameters. The check of the value DisableCompression could be a sign of an attack trying to exploit SMBGhost vulnerability (CVE-2020-0796).

- **Effort:** master

</details>

<details>
<summary>Registry Key Used By Some Old Agent Tesla Samples</summary>

Detects potential use of the RUN registry key to execute some Agent Tesla samples at boot. Prerequisites are to log for Registry events in the Sysmon configuration (events 12 and 13).

- **Effort:** intermediate

</details>

<details>
<summary>Registry Persistence Using 'Image File Execution' And 'SilentProcessExit' Keys</summary>

Detects persistence registry keys. Logging for Registry events is needed, it can be done in the Sysmon configuration (events 12 and 13).

- **Effort:** master

</details>

<details>
<summary>Registry Value Changed Via Windows Run Dialog</summary>

Detects when a user enters a suspicious url command in the windows run dialog. Could be linked to ClickFix. For this rule, you will need to add auditing permissions to this specific key and enable audit registry.

- **Effort:** master

</details>

<details>
<summary>Remote Access Tool Domain</summary>

Detects traffic toward a domain flagged as a Remote Administration Tool (RAT).

- **Effort:** master

</details>

<details>
<summary>Remote Enumeration Of Lateral Movement Groups</summary>

Detects remote sessions that list the members of four local groups relevant to lateral movement. This behavior is common in Active Directory mapping tools such as SharpHound. Legitimate Active Directory auditing and monitoring tools (e.g. Varonis, Netwrix) will also be detected, and can by excluded by applying an alert filter on the SID of the service account (user.id).

- **Effort:** intermediate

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
<summary>Remote Privileged Group Enumeration</summary>

Detects remote listing of local privileged group. Potential false positives, which should justify alert filters, are service accounts and administrators doing maintenance.

- **Effort:** advanced

</details>

<details>
<summary>Remote Registry Management Using Reg Utility</summary>

Remote registry management using REG utility from non-admin workstation. This requires Windows Security events logging.

- **Effort:** master

</details>

<details>
<summary>Remote Service Activity Via SVCCTL Named Pipe</summary>

Detects remote service activity via remote access to the svcctl named pipe

- **Effort:** master

</details>

<details>
<summary>Remote System Discovery Via Telnet</summary>

Detects use of the protocol telnet to access information.

- **Effort:** advanced

</details>

<details>
<summary>Remote Task Creation Via ATSVC Named Pipe</summary>

Detects remote task creation via at.exe or API interacting with ATSVC Named Pipe. This requires Windows Security event logging with the File Share policy.

- **Effort:** intermediate

</details>

<details>
<summary>Rubeus Register New Logon Process</summary>

Detects potential use of Rubeus through registering a new logon process. This rule needs the EventID 4611, which can be configured through Group Policies (Audit Security System Extension)

- **Effort:** master

</details>

<details>
<summary>Rubeus Tool Command-line</summary>

Detects command line parameters used by Rubeus, a toolset to interact with Kerberos and abuse it.

- **Effort:** advanced

</details>

<details>
<summary>SAM Registry Hive Handle Request</summary>

Detects handles requested to SAM registry hive

- **Effort:** advanced

</details>

<details>
<summary>SCM Database Handle Failure</summary>

Detects non-system users failing to get a handle of the SCM database.

- **Effort:** master

</details>

<details>
<summary>SCM Database Privileged Operation</summary>

Detects non-system users performing privileged operation on the SCM database

- **Effort:** master

</details>

<details>
<summary>SEKOIA.IO Intelligence Feed</summary>

Detect threats based on indicators of compromise (IOCs) collected by SEKOIA's Threat and Detection Research team.

- **Effort:** elementary

</details>

<details>
<summary>SOCKS Tunneling Tool</summary>

Detects the usage of a SOCKS tunneling tool, often used by threat actors. These tools often use the socks5 commandline argument, however socks4 can sometimes be used as well. Unfortunately, socks alone (without any number) triggered too many false positives. 

- **Effort:** intermediate

</details>

<details>
<summary>SSH Authorized Key Alteration</summary>

The file authorized_keys is used by SSH server to identify SSH keys that are authorized to connect to the host, alteration of one of those files might indicate a user compromision.

- **Effort:** advanced

</details>

<details>
<summary>SSH Reverse Socks</summary>

Detects the usage of the -R option combined with StrictHostKeyChecking, which is an indication of using SSH for reverse socks.

- **Effort:** intermediate

</details>

<details>
<summary>STRRAT Scheduled Task</summary>

Detect STRRAT when it achieves persistence by creating a scheduled task. STRRAT is a Java-based stealer and remote backdoor, it establishes persistence using this specific command line: 'cmd /c schtasks /create /sc minute /mo 30 /tn Skype /tr "C:\Users\Admin\AppData\Roaming\SAMPLENAME.jar"'

- **Effort:** intermediate

</details>

<details>
<summary>Scheduled Task Creation By Non Privileged User</summary>

Detects scheduled task creation, either executed by a non-system user or a user who is not administrator (the user ID is not S-1-5-18 or S-1-5-18-*). This detection rule doesn't match Sysmon EventID 1 because the user SID is always set to S-1-5-18. 

- **Effort:** master

</details>

<details>
<summary>Schtasks Persistence With High Privileges</summary>

Detection of scheduled task with high privileges used by attacker for persistence.

- **Effort:** elementary

</details>

<details>
<summary>Schtasks Suspicious Parent</summary>

Detects schtasks started from suspicious and/or unusual processes.

- **Effort:** intermediate

</details>

<details>
<summary>Screenconnect Remote Execution</summary>

Detect cmd or powershell remote execution cmdline via ScreenConnect

- **Effort:** intermediate

</details>

<details>
<summary>SeEnableDelegationPrivilege Granted To User Or Machine In Active Directory</summary>

Detects the SeEnableDelegationPrivilege right in Active Directory granted to a user of a computer, it would allow control of other AD user objects

- **Effort:** elementary

</details>

<details>
<summary>Searchindexer Wrong Parent</summary>

Detects if the Search Indexer was executed by a non-legitimate parent process. Search Indexer is the Windows service that handles indexing of your files for Windows Search.

- **Effort:** master

</details>

<details>
<summary>Searchprotocolhost Child Found</summary>

SearchProtocolHost.exe is part of the Windows Indexing Service, an application that indexes files from the local drive making them easier to search. This is a crucial part of the Windows operating system. This process should not create a child process or it is very rare.

- **Effort:** master

</details>

<details>
<summary>Searchprotocolhost Wrong Parent</summary>

Detects if the Search Protocol Host process was executed by a non-legitimate parent process. Search Protocol Host is part of the Windows Indexing Service, a service indexing files on the local drive making them easier to search.

- **Effort:** master

</details>

<details>
<summary>Secure Deletion With SDelete</summary>

Detects renaming of file while deletion with SDelete tool. SDelete is a tool that permits to securely delete files by overwriting them (no recovery possible). Few threat actors are using it to delete traces of their malware.

- **Effort:** intermediate

</details>

<details>
<summary>Security Support Provider (SSP) Added to LSA Configuration</summary>

Detects the addition of a SSP to the registry. This is commonly used for persistence. Upon a reboot or API call, SSP DLLs gain access to encrypted and plaintext passwords stored in Windows. Logging for Registry events is needed for this rule to work (this can be done through Sysmon EventIDs 12 and 13).

- **Effort:** elementary

</details>

<details>
<summary>Sekoia.io EICAR Detection</summary>

Detects observables in Sekoia.io CTI tagged as EICAR, which are fake samples meant to test detection.

- **Effort:** master

</details>

<details>
<summary>Shadow Copies</summary>

Detects command line used to create and list shadow copies. An adversary may attempt to get information on shadow volumes to perform deletion or extract password hashes from the ntds.dit file. This rule requires command line logging or Windows PowerShell events (4104).

- **Effort:** master

</details>

<details>
<summary>Shell PID Injection</summary>

Detects when shells PID are listed and injected in another process. It can be performed to reuse sudo token related to shell in order to elevate privilege and maintain persistence.

- **Effort:** intermediate

</details>

<details>
<summary>Sigma Intelligence Arcane Stealer HTTP Communication</summary>

Detects potential Arcane Stealer communications through the User-Agent.

- **Effort:** elementary

</details>

<details>
<summary>Sigma Intelligence ErrTraffic PowerShell Command Line</summary>

Detects powershell script executed via ErrTraffic infection chain

- **Effort:** elementary

</details>

<details>
<summary>Sigma Intelligence Nanocore Persistence Key</summary>

Nanocore artefacts detection

- **Effort:** intermediate

</details>

<details>
<summary>Sigma Intelligence Pangolin8RAT Working Directory File Artifacts</summary>

Detects access to filesystem artifacts associated with Pangolin8RAT.

- **Effort:** intermediate

</details>

<details>
<summary>Sigma Intelligence Windows DRILLAPP Malware</summary>

Sigma RULE to detect DrillAPP or other malicious launch of edge to disable security measures and abuse permissions.

- **Effort:** intermediate

</details>

<details>
<summary>Sliver DNS Beaconing</summary>

Detects suspicious DNS queries known from Sliver beaconing 

- **Effort:** intermediate

</details>

<details>
<summary>Smbexec.py Service Installation</summary>

Detects the use of smbexec.py tool by detecting a specific service installation

- **Effort:** elementary

</details>

<details>
<summary>Smss Wrong Parent</summary>

Detects if the Smss process was executed by a non-legitimate parent process. Session Manager Subsystem (smss) process is a component of the Microsoft Windows NT family of operating systems.

- **Effort:** master

</details>

<details>
<summary>Socat Relaying Socket</summary>

Socat is a linux tool used to relay local socket or internal network connection, this technics is often used by attacker to bypass security equipment such as firewall

- **Effort:** advanced

</details>

<details>
<summary>Socat Reverse Shell Detection</summary>

Socat is a linux tool used to relay or open reverse shell that is often used by attacker to bypass security equipment.

- **Effort:** elementary

</details>

<details>
<summary>SolarWinds Suspicious File Creation</summary>

Detects SolarWinds process creating a file with a suspicious extension. The process solarwinds.businesslayerhost.exe created an unexpected file whose extension is ".exe", ".ps1", ".jpg", ".png" or ".dll".

- **Effort:** intermediate

</details>

<details>
<summary>SolarWinds Wrong Child Process</summary>

Detects SolarWinds process starting an unusual child process. Process solarwinds.businesslayerhost.exe and solarwinds.businesslayerhostx64.exe created an unexepected child process which doesn't correspond to the legitimate ones.

- **Effort:** intermediate

</details>

<details>
<summary>Spoolsv Wrong Parent</summary>

Detects if the Spoolsv process was executed by a non-legitimate parent process. Printer Spooler Service (Spoolsv) process is responsible for managing spooled print/fax jobs.

- **Effort:** master

</details>

<details>
<summary>Spyware Persistence Using Schtasks</summary>

Detects possible Agent Tesla or Formbook persistence using schtasks. The name of the scheduled task used by these malware is very specific (Updates/randomstring).

- **Effort:** intermediate

</details>

<details>
<summary>SquirrelWaffle Malspam Execution Loading DLL</summary>

Detects cscript running suspicious command to load a DLL. This behavior has been detected in SquirrelWaffle campaign.

- **Effort:** intermediate

</details>

<details>
<summary>Startup Item Created</summary>

Detects when a item is added to the startup directory. An attacker can use this establish persistence.

- **Effort:** intermediate

</details>

<details>
<summary>Sticky Key Like Backdoor Usage</summary>

Detects the usage and installation of a backdoor that uses an option to register a malicious debugger for built-in tools that are accessible in the login screen. Prerequisites are logging for Registry events, which can be done with Sysmon (events 12 and 13).

- **Effort:** elementary

</details>

<details>
<summary>StoneDrill Service Install</summary>

This method detects a service install of the malicious Microsoft Network Realtime Inspection Service service described in StoneDrill report by Kaspersky 

- **Effort:** intermediate

</details>

<details>
<summary>Stop Backup Services</summary>

Detects adversaries attempts to stop backups services or disable Windows previous files versions feature. This could be related to ransomware operators or legit administrators. This rule relies Windows command line logging and registry logging, and PowerShell (ID 4103, 4104).

- **Effort:** master

</details>

<details>
<summary>Successful Brute Force Login From Internet</summary>

Detects a spike of failed login followed by a success one from Internet for a given source and target

- **Effort:** advanced

</details>

<details>
<summary>Successful Overpass The Hash Attempt</summary>

Detects successful logon with logon type 9 (NewCredentials) which matches the Overpass the Hash behavior of e.g Mimikatz's sekurlsa::pth module.

- **Effort:** advanced

</details>

<details>
<summary>Suncrypt Parameters</summary>

Detects SunCrypt ransomware's parameters, most of which are unique.

- **Effort:** elementary

</details>

<details>
<summary>Suspect Svchost Memory Access</summary>

Detects suspect access to svchost process memory such as that used by Invoke-Phantom (v1.0) to kill the winRM windows event logging service.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious ADSI-Cache Usage By Unknown Tool</summary>

Detects the usage of ADSI (LDAP) operations by tools. This may also detect tools like LDAPFragger. It needs file monitoring capabilities (Sysmon Event ID 11 with .sch file creation logging).

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Access To Sensitive File Extensions</summary>

Detects known sensitive file extensions accessed on a network share. This activity could possibly correspond to a malicious one (removing backup, reading sensitive files, etc.).

- **Effort:** master

</details>

<details>
<summary>Suspicious Certificate Request-adcs Abuse</summary>

Detects when a new certificate is requested or granted against Active Directory Certificate Services (AD CS) using a Subject Alternative Name (SAN)

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Cmd File Copy Command To Network Share</summary>

Copy suspicious files through Windows cmd prompt to network share

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Cmd.exe Command Line</summary>

Detection on suspicious cmd.exe command line seen being used by some attackers (e.g. Lazarus with Word macros). This requires Windows process command line logging.

- **Effort:** master

</details>

<details>
<summary>Suspicious CodePage Switch with CHCP</summary>

Detects a code page switch in command line

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious CommandLine Lsassy Pattern</summary>

Detects the characteristic lsassy loop used to identify lsass PIDs

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Commands From MS SQL Server Shell</summary>

Detection of some shell commmands run from a cmd executed by Microsoft MS SQL Server. It could be a sign of xp_cmdshell allowed on the MS-SQL server.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Control Process</summary>

Detects suspicious execution of control.exe process when used to execute a DLL file.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious DLL Loaded Via Office Applications</summary>

Detects suspicious DLL being loaded by an Microsoft Office Product. Considered as suspects are some .NET DLLs, clr.dll, GAC DLL, DSParse (Active Directoryi services API) or Kerberos DLLs which may be loaded by MS Office processes when executing a potentially malicious macro. The prerequisite is to log the Sysmon Event ID 7 (DLL image loaded by process). 

- **Effort:** master

</details>

<details>
<summary>Suspicious DLL Loading By Ordinal</summary>

Detects suspicious DLL Loading by ordinal number in a non legitimate or rare folders. For example, Sofacy (APT28) used this technique to load their Trojan in a campaign of 2018.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious DLL side loading from ProgramData</summary>

Detects suspicious DLL side-loading from C:\ProgramData where the DLL is not signed.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious DNS Child Process</summary>

Detects suspicious processes spawned by the dns.exe process. It could be a great indication of the exploitation of the DNS RCE bug reported in CVE-2020-1350 (SIGRED).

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
<summary>Suspicious Download Links From Legitimate Services</summary>

Detects users clicking on Google docs links to download suspicious files. This technique was used a lot by Bazar Loader in the past.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Driver Loaded</summary>

Checks the registry key for suspicious driver names that are vulnerable most of the time and loaded in a specific location by the KDU tool from hfiref0x. Some drivers are used by several SysInternals tools, which should have been whitelisted in the filter condition. The driver named "DBUtilDrv2" has been removed as it caused too many false positives unfortunately. It can be added under "drv_name" if more coverage is wanted. This rule needs registry key monitoring (can be done with Sysmon Event IDs 12,13 and 14).

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious File Name</summary>

Detects suspicious file name possibly linked to malicious tool.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Finger Usage</summary>

Detects suspicious aged finger.exe tool execution often used in malware attacks nowadays. An attacker can use finger to silently retrieve a command, a script or a payload from a remote server. For example, the tool Darkfinger-C2 uses this technique to download files from the C2 channel.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Hangul Word Processor Child Process</summary>

Detects suspicious Hangul Word Processor (HWP) child process that could indicate an exploitation as used by the Lazarus APT during the Operation Ghost Puppet (2018). This activity could correspond to a maldoc execution related to a .hwp file. Hangul is a proprietary word processing application that supports the Korean written language.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Headless Web Browser Execution To Download File</summary>

Detects a suspicious command used to execute a Chromium-based web browser (Chrome or Edge) using the headless mode, meaning that the browser window wouldn't be visible, and the dump mode to download a file. This technique can be used to fingerprint the compromised host, in particular by the Ducktail infostealer.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Hostname</summary>

Detects suspicious hostnames such as ones with kali in it, to detect kali linux default hosts, but also other hostnames commonly used in attacks. List can be improved according to the environment.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Kerberos Ticket</summary>

Detect suspicious Kerberos ticket based on on their parameters which suggest that it could be forged.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious LDAP-Attributes Used</summary>

Detects the usage of particular AttributeLDAPDisplayNames, which are known for data exchange via LDAP by the tool LDAPFragger and are additionally not commonly used in companies. Careful as the 5136 is only on domain controllers and needs to be activated through the Group Policy.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Microsoft Defender Antivirus Exclusion Command</summary>

Detects PowerShell commands aiming to exclude path, process, IP address, or extension from scheduled and real-time scanning. These commands can be used by attackers or malware to avoid being detected by Windows Defender. Depending on the environment and the installed software, this detection rule could raise false positives. We recommend customizing this rule by filtering legitimate processes that use Windows Defender exclusion command in your environment.

- **Effort:** master

</details>

<details>
<summary>Suspicious Mshta Execution</summary>

Detects suspicious mshta.exe execution patterns, either involving file polyglotism, remote file (http, ftp or ldap) or suspicious location. This technique is often used by threat actors.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Mshta Execution From Wmi</summary>

Detects mshta executed by wmiprvse as parent. It has been used by TA505 with some malicious documents.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Netsh DLL Persistence</summary>

Detects persitence via netsh helper. Netsh interacts with other operating system components using dynamic-link library (DLL) files. Adversaries may establish persistence by executing malicious content triggered by Netsh Helper DLLs.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Network Args In Command Line</summary>

Detection on some commonly observed suspicious processes command lines using HTTP schema with port 443.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious New Printer Ports In Registry</summary>

Detects a suspicious printer port creation in Registry that could be an attempt to exploit CVE-2020-1048. The CVE-2020-1048 consists in gaining persistence, privilege by abusing a flaw in the Print Spooler service to execute a payload whose path is stored in the registry key. To fully use this rule, prerequesites are logging for Registry events in the Sysmon configuration (events 12, 13 and 14).

- **Effort:** master

</details>

<details>
<summary>Suspicious Outbound Kerberos Connection</summary>

Detects suspicious outbound network activity via kerberos default port indicating possible lateral movement or first stage PrivEsc via delegation.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Outlook Child Process</summary>

Detects suspicious child processes of Microsoft Outlook. These child processes are often associated with spearphishing activity.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious PROCEXP152.sys File Created In Tmp</summary>

Detects the creation of the PROCEXP152.sys file in the application-data local temporary folder. This driver is used by Sysinternals Process Explorer but also by KDU (https://github.com/hfiref0x/KDU) or Ghost-In-The-Logs (https://github.com/bats3c/Ghost-In-The-Logs), which uses KDU. Note - Clever attackers may easily bypass this detection by just renaming the driver filename. Therefore just Medium-level and don't rely on it.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious PowerShell Invocations - Generic</summary>

Detects suspicious PowerShell invocation command parameters through command line logging or ScriptBlock Logging.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious PowerShell Invocations - Specific</summary>

Detects suspicious PowerShell invocation command parameters.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious PowerShell Keywords</summary>

Detects keywords that could indicate the use of some PowerShell exploitation framework.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious PrinterPorts Creation (CVE-2020-1048)</summary>

Detects new commands that add new printer port which point to suspicious file

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Process Requiring DLL Starts Without DLL</summary>

Detects potential process injection and hollowing on processes that usually require a DLL to be launched, but are launched without any argument. 

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious PsExec Execution</summary>

Detects execution of PsExec, different from the Sysinternals one. This rule helps to filter out the noise if PsExec is used for legit purposes or if attacker uses a different PsExec client other than Sysinternals one. The prerequisite is to log the Event ID 5145 (by setting "Audit Policy > Object Access > Audit Detailed File Share" to Success/Failure).

- **Effort:** master

</details>

<details>
<summary>Suspicious Regasm Regsvcs Usage</summary>

catch abuse of regsvcs and regasm lolbin by attacker

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Regsvr32 Execution</summary>

Detects suspicious regsvr32.exe executions, either regsvr32 registering a DLL in an unusual repository (temp/, appdata/ or public/), or regsvr32 executed by an unusual parent process, or regsvr32 executing an unusual process, or regsvr32 registering a media file and not a DLL (as seen in IcedID campaigns), or regsvr32 registering a ocx file in appdata/.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Rundll32.exe Executions</summary>

The process rundll32.exe executes a newly dropped DLL with update /i in the command line. This specific technic was observed at least being used by the IcedID loading mechanism dubbed Gziploader. Some other detections are related to LOLBAS (Living Off The Land Binaries, Scripts and Libraries) usages (like the COM registering).

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious SAM Dump</summary>

Detects suspicious SAM dump to AppData repository, as cause by QuarksPwDump and other password dumpers. Logging for Microsoft-Windows-Kernel-General Event ID 16 or Sysmon Event ID 11 is needed.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Scripting In A WMI Consumer</summary>

Detects suspicious scripting in WMI Event Consumers. The rule requires to log WMI Consumers, which can be done through Sysmon's Event IDs 20 and 21.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious TGS requests (Kerberoasting)</summary>

The rule aims at detecting the Kerberoasting technique, when an attacker requests TGS in order to crack them offline. Toease its task, the attacker requests tickets with weak encryption (such as RC4_HMAC_MD5). The rule therefore detects when an user is requesting 5 TGS for different users in 5 minutes.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious TOR Gateway</summary>

Detects suspicious TOR gateways. Gateways are often used by the victim to pay and decrypt the encrypted files without installing TOR. Tor intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Taskkill Command</summary>

Detects rare taskkill command being used. It could be related to Baby Shark malware.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious URI Used In A Lazarus Campaign</summary>

Detects suspicious requests to a specific URI, usually on an .asp page. The website is often compromised.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious URL Requested By Curl Or Wget Commands</summary>

Correlation rule aiming to be multi-source to detect URL with suspicious files extensions (seen on a network level by proxies or firewalls) being requested by curl or wget processes (seen on a host level).

- **Effort:** advanced

</details>

<details>
<summary>Suspicious VBS Execution Parameter</summary>

Detects suspicious VBS file execution with a specific parameter by cscript. It was observed in the Operation CloudHopper.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Windows ANONYMOUS LOGON Local Account Created</summary>

Detects the creation of suspicious accounts simliar to ANONYMOUS LOGON, such as using additional spaces. Created as a covering detection for attackers trying to created an ANONYMOUS LOGON account as it is an account named used in internal Windows events and frequently filtered by attackers.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Windows DNS Queries</summary>

Detects a suspicious Windows command-line process making a DNS query via known abuse text paste web services. This is based on Microsoft Windows Sysmon events (Event ID 22).

- **Effort:** advanced

</details>

<details>
<summary>Suspicious Windows Installer Execution</summary>

Detects suspicious execution of the Windows Installer service (msiexec.exe) which could be used to install a malicious MSI package hosted on a remote server.

- **Effort:** master

</details>

<details>
<summary>Suspicious Windows Script Execution</summary>

Detects wscript.exe or cscript.exe executing a script in user directories (C:\ProgramData or C:\Users) with a .txt extension, which is very suspicious. It could strongly correspond to a malware dropper, as seen during SquirrelWaffle maldoc campaign.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious XOR Encoded PowerShell Command Line</summary>

Detects suspicious powershell process which includes bxor command, alternative obfuscation  method to b64 encoded commands.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious certutil command</summary>

Detects suspicious certutil command which can be used by threat actors to download and/or decode payload. 

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious desktop.ini Action</summary>

Detects unusual processes accessing desktop.ini, which can be leveraged to alter how Explorer displays a folder's content (i.e. renaming files) without changing them on disk.

- **Effort:** advanced

</details>

<details>
<summary>Svchost DLL Search Order Hijack</summary>

Detects svchost process hijacking through DLL loading. IKEEXT and SessionEnv service, as they call LoadLibrary on files that do not exist within C:\Windows\System32\ by default. An attacker can place their malicious logic within the PROCESS_ATTACH block of their library and restart the aforementioned services "svchost.exe -k netsvcs" to gain code execution on a remote machine.

- **Effort:** master

</details>

<details>
<summary>Svchost Modification</summary>

Detects the modification of svchost in the registry.

- **Effort:** advanced

</details>

<details>
<summary>Svchost Wrong Parent</summary>

Detects if the svchost.exe process was executed by a non-legitimate parent process. Svchost (Service Host Process) is a generic host process name for services that run from dynamic-link libraries (DLLs).

- **Effort:** master

</details>

<details>
<summary>SysKey Registry Keys Access</summary>

Detects handle requests and access operations to specific registry keys to calculate the SysKey. The SysKey allows to decrypt Security Account Mannager (SAM) database entries (from registry or hive) and get NTLM, and sometimes LM hashes of local accounts passwords. Adversaries can calculate the Syskey by using RegOpenKeyEx/RegQueryInfoKey API calls to query the appropriate class info and values from the HKLM:\SYSTEM\CurrentControlSet\Control\Lsa\JD, HKLM:\SYSTEM\CurrentControlSet\Control\Lsa\Skew1, HKLM:\SYSTEM\CurrentControlSet\Control\Lsa\GBG, and HKLM:\SYSTEM\CurrentControlSet\Control\Lsa\Data keys.

- **Effort:** elementary

</details>

<details>
<summary>Sysmon Windows File Block Executable</summary>

Sysmon has blocked an executable file from being written to the disk. This could be a malicious binary to investigate.  

- **Effort:** master

</details>

<details>
<summary>Sysprep On AppData Folder</summary>

Detects suspicious Sysprep process start with AppData folder as target (as used by Trojan Syndicasec in Thrip report by Symantec). Sysprep is a Windows tool used to change Windows images from a generalized state to a specialized state, and then back to a generalized state. It can be used to remove all system-specific information and reset the computer.

- **Effort:** intermediate

</details>

<details>
<summary>System Info Discovery</summary>

System info discovery, attempt to detects basic command use to fingerprint a host.

- **Effort:** master

</details>

<details>
<summary>System Network Connections Discovery</summary>

Detects system network connections discovery via powershell and cmd.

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
<summary>TUN/TAP Driver Installation</summary>

Detects the installation of the TUN or TAP driver service, this activity could be related to data exfiltration using tunneling techniques. The TUN/TAP Windows Adapter is a network driver that enables some VPN providers to facilitate a VPN connection to their server. TUN/TAP driver is only used by specific VPNs (e.g. OpenVPN, Wireguard), not by thoses based on IKE protocols (e.g. IPsec).

- **Effort:** intermediate

</details>

<details>
<summary>Tactical RMM Installation</summary>

Detection of common Tactical RMM installation arguments that could be abused by some attackers.

- **Effort:** elementary

</details>

<details>
<summary>Taskhost Wrong Parent</summary>

Detects if the Taskhost process was executed by a non-legitimate parent process. Taskhost is the process of the Windows Task Manager which lists the processes that are currently running on the computer system.

- **Effort:** master

</details>

<details>
<summary>Taskhost or Taskhostw Suspicious Child Found</summary>

Task Host manages pop-up windows when users try to close them in a Windows environment. Taskhost.exe triggers the host process for the task. Task Host is a Windows process designed to alert users when dialog boxes close. It is usually launched when restarting and shutting down a PC, and checks if all programs have been properly closed. This process should not create a child process or it is very rare.

- **Effort:** master

</details>

<details>
<summary>Taskhostw Wrong Parent</summary>

Detects if the Taskhostw process was executed by a non-legitimate parent process. Taskhostw is a software component of Windows service start manager, it starts DLL-based Windows services when the computer boots up.

- **Effort:** master

</details>

<details>
<summary>Telegram Bot API Request</summary>

Detects suspicious DNS queries to api.telegram.org used by Telegram Bots of any kind

- **Effort:** advanced

</details>

<details>
<summary>Tmutil Delete Backups</summary>

Detects when the utility tmutil is used to delete backups. The Time Machine utility is used to restore data from backups, add or remove exclusions, and compare backups.

- **Effort:** elementary

</details>

<details>
<summary>Tmutil Disabled</summary>

Detects when the utility tmutil is disabled. The Time Machine utility is used to restore data from backups, add or remove exclusions, and compare backups.

- **Effort:** elementary

</details>

<details>
<summary>Tmutil Exclude File From Backups</summary>

Detects when the utility tmutil is used to exclude paths from backups.

- **Effort:** master

</details>

<details>
<summary>Transferring Files With Credential Data Via Network Shares</summary>

Detects file transfer of sensitive files which contain credential data using network shares.

- **Effort:** intermediate

</details>

<details>
<summary>TrevorC2 HTTP Communication</summary>

Detects TrevorC2 HTTP communication based on the HTTP request URI and the user-agent. 

- **Effort:** elementary

</details>

<details>
<summary>Trickbot Malware Activity</summary>

Detects Trickbot malware process tree pattern in which rundll32.exe is parent of wermgr.exe.

- **Effort:** intermediate

</details>

<details>
<summary>TrustedInstaller Impersonation</summary>

The rule detects attempts to impersonate TrustedInstaller. TrustedInstaller rights could allow a threat actor to delete or modify protected file or create/delete/modify files in protected folders. This technique is used by threat actors to disable Windows Defender.

- **Effort:** intermediate

</details>

<details>
<summary>Turla Named Pipes</summary>

Detects a named pipe used by Turla group samples. Prerequisites: Logging for PipeEvents is needed in Sysmon config

- **Effort:** elementary

</details>

<details>
<summary>UAC Bypass Using Fodhelper</summary>

Detects UAC bypass method using Fodhelper after setting the proper registry key, used in particular by Agent Tesla (RAT) or more recently by Earth Luscas. Prerequisites are logging for Registry events in the Sysmon configuration (events 12 and 13).

- **Effort:** intermediate

</details>

<details>
<summary>UAC Bypass Via Sdclt</summary>

Detects changes to HKCU\Software\Classes\exefile\shell\runas\command\isolatedCommand by an attacker in order to bypass User Account Control (UAC)

- **Effort:** elementary

</details>

<details>
<summary>UAC Bypass via Event Viewer</summary>

Detects UAC bypass method using Windows event viewer. 

- **Effort:** intermediate

</details>

<details>
<summary>Unsigned Driver Loaded From Suspicious Location</summary>

Detects when a driver is unsigned and loaded from a suspicious directory.

- **Effort:** advanced

</details>

<details>
<summary>Unsigned Image Loaded Into LSASS Process</summary>

Loading unsigned image (DLL, EXE) into LSASS process. To activate this rule you need to monitor loaded images into the LSASS process, this can be done with SYSMON Event ID 7.

- **Effort:** advanced

</details>

<details>
<summary>Ursnif Registry Key</summary>

Detects a new registry key created by Ursnif malware. The rule requires to log for Registry Events, which can be done using SYsmon's Event IDs 12,13 and 14.

- **Effort:** elementary

</details>

<details>
<summary>Usage Of Procdump With Common Arguments</summary>

Detects the usage of Procdump sysinternals tool with some common arguments and followed by common patterns.

- **Effort:** advanced

</details>

<details>
<summary>Usage Of Sysinternals Tools</summary>

Detects the usage of Sysinternals Tools due to accepteula key being added to Registry. The rule detects it either from the command line usage or from the regsitry events. For the later prerequisite is logging for registry events in the Sysmon configuration (events 12 and 13).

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
<summary>User Added To Admin Group Via Cmd</summary>

Detects the use of different commands to add a user to an admin group.

- **Effort:** advanced

</details>

<details>
<summary>User Added to Local Administrators</summary>

Detects when user accounts are added which could be legitimate activity or a sign of privilege escalation activity, Potential False-Positives Legitimate administrative activity WinRM clients

- **Effort:** master

</details>

<details>
<summary>User Couldn't Call A Privileged Service LsaRegisterLogonProcess</summary>

The LsaRegisterLogonProcess function verifies that the application making the function call is a logon process by checking that it has the SeTcbPrivilege privilege set. Possible Rubeus tries to get a handle to LSA. This rule requires to log the Event ID 4673, which can be done by updating the Audit Policy.

- **Effort:** master

</details>

<details>
<summary>VSCode Tunnel Shell Exec</summary>

Using VSCode and its remote tunnel access feature to run a terminal and execute commands. This could be a legit use, but also has been observed being used by some attackers.

- **Effort:** advanced

</details>

<details>
<summary>Venom Multi-hop Proxy agent detection</summary>

Detects Venom Multi-hop Proxy agent.

- **Effort:** intermediate

</details>

<details>
<summary>WCE wceaux.dll Creation</summary>

Detects wceaux.dll creation while Windows Credentials Editor (WCE) is executed.

- **Effort:** intermediate

</details>

<details>
<summary>WMI DLL Loaded Via Office</summary>

Detects Windows Management Instrumentation (WMI) DLL loaded via Office process. This activity may correspond to VBA macro executing WMI commands, which is highly suspicious. The prerequisite is to log Loaded DLLs images, which can be done with the Sysmon Event ID 7 (DLL image loaded by process).

- **Effort:** master

</details>

<details>
<summary>WMI Event Subscription</summary>

Detects creation of WMI event subscription persistence method 

- **Effort:** advanced

</details>

<details>
<summary>WMI Fingerprint Commands</summary>

Detects attacker fingerprint activities based on the correlation of specific WMIC commands. This has been observed with Aurora malware.

- **Effort:** advanced

</details>

<details>
<summary>WMI Install Of Binary</summary>

Detection of WMI used to install a binary on the host. It is often used by attackers as a signed binary to infect an host.

- **Effort:** elementary

</details>

<details>
<summary>WMI Persistence Command Line Event Consumer</summary>

Detects WMI command line event consumers.

- **Effort:** elementary

</details>

<details>
<summary>WMI Persistence Script Event Consumer File Write</summary>

Detects file writes through WMI script event consumer.

- **Effort:** advanced

</details>

<details>
<summary>WMIC Command To Determine The Antivirus</summary>

Detects WMIC command to determine the antivirus on a system, characteristic of the ZLoader malware (and possibly others)

- **Effort:** advanced

</details>

<details>
<summary>WMIC Loading Scripting Libraries</summary>

Detects threat actors proxy executing code and bypassing application controls by leveraging wmic and the `/FORMAT` argument switch to download and execute an XSL file (i.e js, vbs, etc).   The rule requires to log Loaded DLLs to work properly, which can be done using Sysmon Event ID 7.

- **Effort:** master

</details>

<details>
<summary>WMIC Uninstall Product</summary>

Detects products being uninstalled using WMIC command.

- **Effort:** intermediate

</details>

<details>
<summary>WMImplant Hack Tool</summary>

WMImplant is a powershell framework used by attacker for reconnaissance and exfiltration, this rule attempts to detect WMimplant arguments and invokes commands. 

- **Effort:** advanced

</details>

<details>
<summary>Wdigest Enable UseLogonCredential</summary>

Detects modification of the Windows Registry value of HKLM\SYSTEM\CurrentControlSet\Control\SecurityProviders\WDigest\UseLogonCredential. This technique is used to extract passwords in clear-text using WDigest. The rule requires to log for Registry Events, which can be done using Sysmon Event IDs 12, 13 and 14.

- **Effort:** elementary

</details>

<details>
<summary>Web Application Launching Shell</summary>

Detects when a web application launches a shell.

- **Effort:** master

</details>

<details>
<summary>Webshell Creation</summary>

Detects possible webshell file creation. It requires File Creation monitoring, which can be done using Sysmon's Event ID 11. However the recommended SwiftOnSecurity configuration does not fully cover the needs for this rule, it needs to be updated with the proper file names extensions.

- **Effort:** master

</details>

<details>
<summary>WerFaultSecure Abuse</summary>

Detect usage of the software vulnerability of WerFaultSecure to suspend the processes of EDRs, and bypass detection. It has been implemented in the tool EDR-Freeze.

- **Effort:** advanced

</details>

<details>
<summary>Werfault DLL Injection</summary>

Werfault DLL search order look first in the current file, which lets an attacker use th legitimate exe to run its own DLL.  

- **Effort:** intermediate

</details>

<details>
<summary>WiFi Credentials Harvesting Using Netsh</summary>

Detects the harvesting of WiFi credentials using netsh.exe.

- **Effort:** advanced

</details>

<details>
<summary>Windows Credential Editor Registry Key</summary>

Detects the use of Windows Credential Editor (WCE). Prerequisites are logging for Registry events in the Sysmon configuration (events 12 and 13).

- **Effort:** elementary

</details>

<details>
<summary>Windows Defender Deactivation Using PowerShell Script</summary>

Detects attempts to deactivate Windows Defender with PowerShell using ScriptBlockLogging.

- **Effort:** master

</details>

<details>
<summary>Windows Defender Logging Modification Via Registry</summary>

Detects when the logging for defender is disabled in the registry.

- **Effort:** elementary

</details>

<details>
<summary>Windows Firewall Changes</summary>

Detects changes on Windows Firewall configuration

- **Effort:** master

</details>

<details>
<summary>Windows Registry Persistence COM Key Linking</summary>

Detects COM object hijacking via TreatAs subkey. Logging for Registry events is needed in the Sysmon configuration with this kind of rule `<TargetObject name="testr12" condition="end with">\TreatAs\(Default)</TargetObject>`.

- **Effort:** master

</details>

<details>
<summary>Windows Registry Persistence COM Search Order Hijacking</summary>

Detects potential COM object hijacking leveraging the COM Search Order. Logging for Registry events is needed, it can be done with Sysmon's Event IDs 12 and 13. Alert filters are highly encouraged for such kind of rule.

- **Effort:** master

</details>

<details>
<summary>Windows Sandbox Start</summary>

Detection of Windows Sandbox started from the command line with a config file or interactively using a WSB file.

- **Effort:** master

</details>

<details>
<summary>Windows Suspicious Scheduled Task Creation</summary>

The rule identify creation of new scheduled task who run suspicious commands.

- **Effort:** master

</details>

<details>
<summary>Windows Suspicious Service Creation</summary>

Detects the creation of a new suspicious service - attacker could use MSRPC to create a remote service

- **Effort:** intermediate

</details>

<details>
<summary>Windows Update LolBins</summary>

This rule try to detect a suspicious behavior of wuauclt.exe (windows update client) that could be a lolbins. Wuauctl.exe could be used to execute a malicious program.

- **Effort:** elementary

</details>

<details>
<summary>Wininit Wrong Parent</summary>

Windows Boot is a background application launcher for the Windows operating system. Wininit.exe is responsible for performing the Windows initialization process. This rule analyse if the parent of this process is a legitimate one or not.

- **Effort:** master

</details>

<details>
<summary>Winlogon wrong parent</summary>

Winlogon.exe is a process that performs the Windows login management function, handling user login and logout in Windows. You see this process in action whenever the operating system asks you for your username and password. It is also responsible for loading user profiles after login, this supports automated login (when relevant) and keyboard and mouse inactivity monitoring to decide when to invoke the screen saver. This rule analyse if the parent of this process is a legitimate one or not.

- **Effort:** master

</details>

<details>
<summary>Winrshost Wrong Parent</summary>

Detects if the Winrshosts process was executed by a non-legitimate parent process The winrshost.exe is a Host Process for WinRM's Remote Shell plugin.

- **Effort:** master

</details>

<details>
<summary>Winword Document Droppers</summary>

Detects specific process characteristics of word document droppers. This techniques has been used by Maze ransomware operators.

- **Effort:** elementary

</details>

<details>
<summary>Wmic Process Call Creation</summary>

The WMI command-line (WMIC) utility provides a command-line interface for Windows Management Instrumentation (WMI). WMIC is compatible with existing shells and utility commands. Although WMI is supposed to be an administration tool, it is wildy abused by threat actors. One of the reasons is WMI is quite stealthy. This rule detects the wmic command line launching a process on a remote or local host.

- **Effort:** intermediate

</details>

<details>
<summary>Wmic Service Call</summary>

Detects either remote or local code execution using wmic tool.

- **Effort:** intermediate

</details>

<details>
<summary>Wmic Suspicious Commands</summary>

Detects suspicious commands used by the process wmic to get informations on the system.

- **Effort:** advanced

</details>

<details>
<summary>Wsmprovhost Wrong Parent</summary>

Detects if the Wsmprovhost process was executed by a non-legitimate parent process. The PowerShell host wsmprovhost.exe is a proxy process executed remotely through PowerShell when using Windows Remote Management (WinRM).

- **Effort:** master

</details>

<details>
<summary>XCopy Suspicious Usage</summary>

Detects the usage of xcopy with suspicious command line options (used by Judgment Panda APT in the past). The rule is based on command line only in case xcopy is renamed.

- **Effort:** advanced

</details>

<details>
<summary>XSL Script Processing And SquiblyTwo Attack</summary>

Detection of an attack where adversaries may bypass application control and obscure execution of code by embedding scripts inside XSL files. Another variation of this technique, dubbed "Squiblytwo", involves to invoke JScript or VBScript within an XSL file.

- **Effort:** intermediate

</details>

<details>
<summary>ZIP LNK Infection Chain</summary>

Detection of an ZIP download followed by a child-process of explorer, followed by multiple Windows processes.This is widely used as an infection chain mechanism.

- **Effort:** advanced

</details>

<details>
<summary>xWizard Execution</summary>

Detects the execution of Xwizard tool with specific arguments which utilized to run custom class properties.

- **Effort:** master

</details>
