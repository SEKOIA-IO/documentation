### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **GraphAPI for Microsoft Entra ID / Azure AD**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x GraphAPI for Microsoft Entra ID / Azure AD on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_a9b9f7be-a036-4e10-a407-53bc3b8308b4_do_not_edit_manually.json)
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
<summary>Authentication Impossible Travel</summary>

Detects impossible travel when performing authentication from a source IP address, grouped by user name. This could require some alert filtering for some user generic accounts, and known IP address range. Microsoft / Office 365 format is not covered by this rule.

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
<summary>Entra ID Password Compromised By Known Credential Testing Tool</summary>

Detects a sign-in that has a correlation ID known to be used by malicious credential testing scripts. Note that even if the sign-in was blocked by MFA (error 50074) or device authentication (error 50097), these verifications only occur after the correct password was submitted. The account's password must still be considered compromised, and be changed.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (CEPHAS 2FA)</summary>

Detects a sign-in attempt with known characteristics of the adversary-in-the-middle phishing kit CEPHAS 2FA.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (Gabagool)</summary>

Detects a sign-in attempt with known characteristics of the adversary-in-the-middle phishing kit Gabagool. The `filter_password_spraying` exclusion corresponds to a password spraying tool which is already detected by the rule `Entra ID Password Compromised By Known Credential Testing Tool`.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (Greatness)</summary>

Detects a sign-in attempt with known characteristics of the adversary-in-the-middle phishing kit Greatness.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (Mamba 2FA)</summary>

Detects a sign-in attempt with known characteristics of the adversary-in-the-middle phishing kit tracked by Sekoia.io as Mamba 2FA.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (Rockstar 2FA)</summary>

Detects a sign-in attempt with known characteristics of the adversary-in-the-middle phishing kit Rockstar 2FA.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (Sneaky 2FA)</summary>

Detects a sign-in attempt with an impossible device shift characteristic of the adversary-in-the-middle phishing kit Sneaky 2FA.

- **Effort:** elementary

</details>

<details>
<summary>Entra ID Sign-In Via Known AiTM Phishing Kit (Tycoon 2FA)</summary>

Detects a sign-in attempt with known characteristics of the adversary-in-the-middle phishing kit Tycoon 2FA.

- **Effort:** elementary

</details>

<details>
<summary>Exfiltration Domain</summary>

Detects traffic toward a domain flagged as a possible exfiltration vector.

- **Effort:** master

</details>

<details>
<summary>Impacket Addcomputer</summary>

Detects suspicious computer account creation based on impacket default pattern

- **Effort:** intermediate

</details>

<details>
<summary>Login Brute-Force Successful On AzureAD From Single IP Address</summary>

A user has attempted to login several times (brute-force) on AzureAD and succeeded to login, all from the same source IP address and in a timerange of 5 minutes.

- **Effort:** advanced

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
<summary>Microsoft Entra ID (Azure AD) Login Failed Brute-Force From Single IP Address</summary>

A user has attempted to login several times (brute-force) on AzureAD and failed every time, all from the same source IP address and in a timerange of 5 minutes.

- **Effort:** advanced

</details>

<details>
<summary>Microsoft Entra ID (Azure AD) Successful Password Spraying From Single IP Address</summary>

An IP address performed several failed logins on multiple users to then have a successful login on one of them. Note that even if the sign-in was blocked by MFA (error 50074/50076/50158) or conditional access (error 50097/53003), these verifications only occur after the correct password was submitted. The account's password must still be considered compromised, and be changed.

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
