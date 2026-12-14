### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **SonicWall Firewall**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x SonicWall Firewall on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_ee0b3023-524c-40f6-baf5-b69c7b679887_do_not_edit_manually.json)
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
<summary>Burp Suite Tool Detected</summary>

Burp Suite is a cybersecurity tool. When used as a proxy service, its purpose is to intercept packets and modify them to send them to the server. Burp Collaborator is a network service that Burp Suite uses to help discover many kinds of vulnerabilities (vulnerabilities scanner).

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2017-11882 Microsoft Office Equation Editor Vulnerability</summary>

Detects the exploitation of CVE-2017-11882 vulnerability. The Microsoft Office Equation Editor has no reason to do a network request or drop an executable file. This requires a sysmon configuration with file and network events.

- **Effort:** master

</details>

<details>
<summary>CVE-2018-11776 Apache Struts2</summary>

Apache Struts versions 2.3 to 2.3.34 and 2.5 to 2.5.16 suffer from possible Remote Code Execution when alwaysSelectFullNamespace is true (either by user or a plugin like Convention Plugin) and then: results are used with no namespace and in same time, its upper package have no or wildcard namespace and similar to results, same possibility when using url tag which doesn't have value and action set and in same time, its upper package have no or wildcard namespace.

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2019-0604 SharePoint</summary>

Detects the exploitation of the SharePoint vulnerability (CVE-2019-0604).

- **Effort:** advanced

</details>

<details>
<summary>CVE-2020-0688 Microsoft Exchange Server Exploit</summary>

Detects the exploitation of CVE-2020-0688. The POC exploit a .NET serialization vulnerability in the Exchange Control Panel (ECP) web page. The vulnerability is due to Microsoft Exchange Server not randomizing the keys on a per-installation basis resulting in them using the same validationKey and decryptionKey values. With knowledge of these, values an attacker can craft a special viewstate to use an OS command to be executed by NT_AUTHORITY\SYSTEM using .NET deserialization. To exploit this vulnerability, an attacker needs to leverage the credentials of an account it had already compromised to authenticate to OWA.

- **Effort:** elementary

</details>

<details>
<summary>CVE-2020-1147 SharePoint</summary>

Detection of SharePoint vulnerability CVE-2020-1147.

- **Effort:** advanced

</details>

<details>
<summary>CVE-2020-14882 Oracle WebLogic Server</summary>

Detects the exploitation of the Oracle WebLogic Server vulnerability (CVE-2020-16952).

- **Effort:** advanced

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
<summary>CVE-2021-21972 VMware vCenter</summary>

The vSphere Client (HTML5) contains a remote code execution vulnerability in a vCenter Server plugin. A malicious actor with network access to port 443 may exploit this issue to execute commands with unrestricted privileges on the underlying operating system that hosts vCenter Server. This affects VMware vCenter Server (7.x before 7.0 U1c, 6.7 before 6.7 U3l and 6.5 before 6.5 U3n) and VMware Cloud Foundation (4.x before 4.2 and 3.x before 3.10.1.2). POST request on the following PATH "/ui/vropspluginui/rest/services/uploadova". If in response body (500) the words it has "uploadFile", that means the vCenter is available to accept files via POST without any restrictions.

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2021-21985 VMware vCenter</summary>

The VMware vSphere Client (HTML5) contains a remote code execution vulnerability due to lack of input validation in the Virtual SAN Health Check plug-in which is enabled by default in vCenter Server. A malicious actor with network access to port 443 may exploit this issue to execute commands with unrestricted privileges on the underlying operating system that hosts vCenter Server. This affects VMware vCenter Server (7.0 before 7.0 U2b, 6.7 before 6.7 U3n and 6.5 before 6.5 U3p) and VMware Cloud Foundation (4.x before 4.2.1 and 3.x before 3.10.2.1).

- **Effort:** advanced

</details>

<details>
<summary>CVE-2021-22123 Fortinet FortiWeb OS Command Injection</summary>

Detects Fortinet FortiWeb OS Command Injection (August 2021) vulnerability exploitation attempt. A remote, authenticated attacker can execute arbitrary commands on the system hosting a vulnerable FortiWeb WAF by sending a POST request with the command in the name field. At the time of writing this rule, it would appear that the request would respond in code 500 for a successful exploitation attempt.

- **Effort:** advanced

</details>

<details>
<summary>CVE-2021-22893 Pulse Connect Secure RCE Vulnerability</summary>

Detects potential exploitation of the authentication by-pass vulnerability that can allow an unauthenticated user to perform remote arbitrary file execution on the Pulse Connect Secure gateway. It is highly recommended to apply the Pulse Secure mitigations and seach for indicators of compromise on affected servers if you are in doubt over the integrity of your Pulse Connect Secure product.

- **Effort:** intermediate

</details>

<details>
<summary>CVE-2021-26855 Exchange SSRF</summary>

Detects the exploitation of ProyxLogon vulerability on Exchange servers.

- **Effort:** advanced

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
<summary>Correlation Potential DNS Tunnel</summary>

Detects domain name which is longer than 62 characters and requested at least 50 times in a 10 minutes range time. Long domain names are distinctive of DNS tunnels.

- **Effort:** advanced

</details>

<details>
<summary>Covenant Default HTTP Beaconing</summary>

Detects potential Covenant communications through the user-agent and specific urls

- **Effort:** intermediate

</details>

<details>
<summary>Credential Dump Tools Related Files</summary>

Detects processes or file names related to credential dumping tools and the dropped files they generate by default.

- **Effort:** advanced

</details>

<details>
<summary>Cryptomining</summary>

Detection of domain names potentially related to cryptomining activities.

- **Effort:** master

</details>

<details>
<summary>DNS Query For Iplookup</summary>

Detects dns query of observables tagged as iplookup.

- **Effort:** master

</details>

<details>
<summary>Detect requests to Konni C2 servers</summary>

This rule detects requests to Konni C2 servers. These patterns come from an analysis done in 2022, September.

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
<summary>EvilProxy Phishing Domain</summary>

Detects subdomains potentially generated by the EvilProxy adversary-in-the-middle phishing platform. Inspect the other subdomains of the domain to identify the landing page, and determine if the user submitted credentials. This rule has a small percentage of false positives on legitimate domains.

- **Effort:** intermediate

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
<summary>FoggyWeb HTTP Default GET/POST Requests</summary>

Detects GET or POST request pattern observed within the first FoggyWeb campaign detected by Microsoft.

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
<summary>Koadic MSHTML Command</summary>

Detects Koadic payload using MSHTML module

- **Effort:** intermediate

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
<summary>Nimbo-C2 User Agent</summary>

Nimbo-C2 Uses an unusual User-Agent format in its implants.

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
<summary>Potential LokiBot User-Agent</summary>

Detects potential LokiBot communications through the user-agent

- **Effort:** intermediate

</details>

<details>
<summary>Privilege Escalation Awesome Scripts (PEAS)</summary>

Detect PEAS privileges escalation scripts and binaries

- **Effort:** elementary

</details>

<details>
<summary>Process Trace Alteration</summary>

PTrace syscall provides a means by which one process ("tracer") may observe and control the execution of another process ("tracee") and examine and change the tracee's memory and registers. Attacker might want to abuse ptrace functionnality to analyse memory process. It requires to be admin or set ptrace_scope to 0 to allow all user to trace any process.

- **Effort:** advanced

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
<summary>Raccoon Stealer 2.0 Legitimate Third-Party DLL Download URL</summary>

Detects Raccoon Stealer 2.0 malware downloading legitimate third-party DLLs from its C2 server. These legitimate DLLs are used by the information stealer to collect data on the compromised hosts.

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
<summary>Suspicious Download Links From Legitimate Services</summary>

Detects users clicking on Google docs links to download suspicious files. This technique was used a lot by Bazar Loader in the past.

- **Effort:** intermediate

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
<summary>Suspicious TOR Gateway</summary>

Detects suspicious TOR gateways. Gateways are often used by the victim to pay and decrypt the encrypted files without installing TOR. Tor intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** advanced

</details>

<details>
<summary>Suspicious URI Used In A Lazarus Campaign</summary>

Detects suspicious requests to a specific URI, usually on an .asp page. The website is often compromised.

- **Effort:** intermediate

</details>

<details>
<summary>Suspicious Windows DNS Queries</summary>

Detects a suspicious Windows command-line process making a DNS query via known abuse text paste web services. This is based on Microsoft Windows Sysmon events (Event ID 22).

- **Effort:** advanced

</details>

<details>
<summary>System Info Discovery</summary>

System info discovery, attempt to detects basic command use to fingerprint a host.

- **Effort:** master

</details>

<details>
<summary>TOR Usage Generic Rule</summary>

Detects TOR usage globally, whether the IP is a destination or source. TOR is short for The Onion Router, and it gets its name from how it works. TOR intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** master

</details>

<details>
<summary>Telegram Bot API Request</summary>

Detects suspicious DNS queries to api.telegram.org used by Telegram Bots of any kind

- **Effort:** advanced

</details>

<details>
<summary>TrevorC2 HTTP Communication</summary>

Detects TrevorC2 HTTP communication based on the HTTP request URI and the user-agent. 

- **Effort:** elementary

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
