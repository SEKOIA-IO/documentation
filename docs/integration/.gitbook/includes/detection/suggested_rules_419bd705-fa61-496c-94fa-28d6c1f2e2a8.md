### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **Broadcom/Symantec Endpoint Security**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x Broadcom/Symantec Endpoint Security on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_419bd705-fa61-496c-94fa-28d6c1f2e2a8_do_not_edit_manually.json)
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
<summary>Advanced IP Scanner</summary>

Detects the use of Advanced IP Scanner. Seems to be a popular tool for ransomware groups.

- **Effort:** master

</details>

<details>
<summary>AutoIt3 Execution From Suspicious Folder</summary>

Detects AutoIt3 execution from an unusual/suspicious folder. Legitimate folders are "Program Files" and "AppData\\Local". AutoIt3.exe is a legitimate process used to execute AutoIt program files, which are used by legitimate software, custom scripts, but also malware. Finding AutoIt3 execution from unusual/suspicious folder can help detect malware activities, such as DarkGate execution. The detection rule can be tailored to your environment and your use of AutoIt3 by filtering out folder's execution of legitimate applications or scripts.

- **Effort:** advanced

</details>

<details>
<summary>Bloodhound and Sharphound Tools Usage</summary>

Detects default process names and default command line parameters used by Bloodhound and Sharphound tools.

- **Effort:** intermediate

</details>

<details>
<summary>Broadcom/Symantec Endpoint Security Event Blocked</summary>

Broadcom/Symantec Endpoint Security blocked an action. Careful when activating this rule, it generates lots of events that are not always relevant for detection.

- **Effort:** master

</details>

<details>
<summary>Broadcom/Symantec Endpoint Security Event Cleaned</summary>

Broadcom/Symantec Endpoint Security had cleaned action. Careful when activating this rule, it generates lots of events that are not always relevant for detection.

- **Effort:** master

</details>

<details>
<summary>Broadcom/Symantec Endpoint Security Event Quarantined</summary>

Broadcom/Symantec Endpoint Security had a quarantined action. Careful when activating this rule, it generates lots of events that are not always relevant for detection.

- **Effort:** master

</details>

<details>
<summary>Broadcom/Symantec Endpoint Security Event Terminate</summary>

Broadcom/Symantec Endpoint Security had a process terminate action. Careful when activating this rule, it generates lots of events that are not always relevant for detection.

- **Effort:** master

</details>

<details>
<summary>Burp Suite Tool Detected</summary>

Burp Suite is a cybersecurity tool. When used as a proxy service, its purpose is to intercept packets and modify them to send them to the server. Burp Collaborator is a network service that Burp Suite uses to help discover many kinds of vulnerabilities (vulnerabilities scanner).

- **Effort:** intermediate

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
<summary>CVE-2021-4034 Polkit's pkexec</summary>

Detection of Polkit's pkexec exploit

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
<summary>Cobalt Strike Default Beacons Names</summary>

Detects the default names of Cobalt Strike beacons / payloads.

- **Effort:** intermediate

</details>

<details>
<summary>Correlation Potential DNS Tunnel</summary>

Detects domain name which is longer than 62 characters and requested at least 50 times in a 10 minutes range time. Long domain names are distinctive of DNS tunnels.

- **Effort:** advanced

</details>

<details>
<summary>Correlation Priv Esc Via Remote Thread</summary>

Detect a process that obtains system privilege via a remote thread

- **Effort:** intermediate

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
<summary>Disabled Service</summary>

Service disabling can be abused by attacker to deny security mecanisms (eg: firewall, EDR, ect) and it is also often used by cryptominer to exploit as much RAM & CPU as possible on infected host. The prerequisites are to enable monitoring of the truncate, rename and unlink syscalls using Auditbeat.

- **Effort:** advanced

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
<summary>Dynamic DNS Contacted</summary>

Detect communication with dynamic dns domain. This kind of domain is often used by attackers. This rule can trigger false positive in non-controlled environment because dynamic dns is not always malicious.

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
<summary>Legitimate Process Execution From Unusual Folder</summary>

Detects the execution of a legitimate, windows built-in process name from an unusual / suspicious folder. Legitimate folders are c:\windows\system32\, \SystemRoot\system32\, c:\windows\syswow64\ and c:\windows\winsxs\. Many malwares/attackers use legitimate names to masquerade but if they are not Administrator yet, they often can't write file into these legitimate folders.

- **Effort:** advanced

</details>

<details>
<summary>Linux Masquerading Space After Name</summary>

This detection rule identifies a process created from an executable with a space appended to the end of the name.

- **Effort:** intermediate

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
<summary>Phorpiex Process Masquerading</summary>

Detects specific process executable path used by the Phorpiex botnet to masquerade its system process network activity. It looks for a pattern of a system process executable name that is not legitimate and running from a folder that is created via a random algorithm 13-15 numbers long.

- **Effort:** elementary

</details>

<details>
<summary>Possible Malicious File Double Extension</summary>

Detects request to potential malicious file with double extension

- **Effort:** elementary

</details>

<details>
<summary>Potential DNS Tunnel</summary>

Detects domain name which is longer than 62 characters. Long domain names are distinctive of DNS tunnels.

- **Effort:** advanced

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
<summary>SELinux Disabling</summary>

An attacker can disable SELinux to make workstation or server compromise easier as it disables several protections.

- **Effort:** intermediate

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
<summary>Tactical RMM Installation</summary>

Detection of common Tactical RMM installation arguments that could be abused by some attackers.

- **Effort:** elementary

</details>

<details>
<summary>Telegram Bot API Request</summary>

Detects suspicious DNS queries to api.telegram.org used by Telegram Bots of any kind

- **Effort:** advanced

</details>

<details>
<summary>Venom Multi-hop Proxy agent detection</summary>

Detects Venom Multi-hop Proxy agent.

- **Effort:** intermediate

</details>

<details>
<summary>WMI Persistence Script Event Consumer File Write</summary>

Detects file writes through WMI script event consumer.

- **Effort:** advanced

</details>

<details>
<summary>Windows Sandbox Start</summary>

Detection of Windows Sandbox started from the command line with a config file or interactively using a WSB file.

- **Effort:** master

</details>
