### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **Blue41 Detections and Audit**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x Blue41 Detections and Audit on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_547aa49e-c29a-4dbf-992b-c5cc0db19f17_do_not_edit_manually.json)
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
<summary>Aspnet Compiler</summary>

Detects the starts of aspnet compiler.

- **Effort:** advanced

</details>

<details>
<summary>Bloodhound and Sharphound Tools Usage</summary>

Detects default process names and default command line parameters used by Bloodhound and Sharphound tools.

- **Effort:** intermediate

</details>

<details>
<summary>Blue41 Detection Critical Severity</summary>

Blue41 raised a critical severity detection on an AI agent, such as sensitive data in a tool response or a guardrail violation.

- **Effort:** master

</details>

<details>
<summary>Blue41 Detection Error Severity</summary>

Blue41 raised an error severity detection on an AI agent, such as sensitive data in a tool response or a guardrail violation.

- **Effort:** master

</details>

<details>
<summary>Blue41 Detection Warning Severity</summary>

Blue41 raised a warning severity detection on an AI agent, such as sensitive data in a tool response or a guardrail violation.

- **Effort:** master

</details>

<details>
<summary>Burp Suite Tool Detected</summary>

Burp Suite is a cybersecurity tool. When used as a proxy service, its purpose is to intercept packets and modify them to send them to the server. Burp Collaborator is a network service that Burp Suite uses to help discover many kinds of vulnerabilities (vulnerabilities scanner).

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
<summary>DNS Query For Iplookup</summary>

Detects dns query of observables tagged as iplookup.

- **Effort:** master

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
<summary>PasswordDump SecurityXploded Tool</summary>

Detects the execution of the PasswordDump SecurityXploded Tool

- **Effort:** elementary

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
<summary>Potential LokiBot User-Agent</summary>

Detects potential LokiBot communications through the user-agent

- **Effort:** intermediate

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
<summary>Sign-In Via Known AiTM Phishing Kit</summary>

Detects a sign-in attempt from an IP address belonging to a known adversary-in-the-middle phishing kit.

- **Effort:** elementary

</details>

<details>
<summary>Suspicious Double Extension</summary>

Detects suspicious use of an .exe extension after a non-executable file extension like .pdf.exe, a set of spaces or underlines to cloak the executable file in spearphishing campaigns

- **Effort:** advanced

</details>

<details>
<summary>Suspicious TOR Gateway</summary>

Detects suspicious TOR gateways. Gateways are often used by the victim to pay and decrypt the encrypted files without installing TOR. Tor intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** advanced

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
