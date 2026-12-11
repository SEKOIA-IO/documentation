### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **AWS CloudTrail**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x AWS CloudTrail on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_d3a813ac-f9b5-451c-a602-a5994544d9ed_do_not_edit_manually.json)
<details>
<summary>AWS CloudTrail Config DeleteConfigurationRecorder</summary>

Detects when the Configuration Recorder was deleted. The configuration recorder is used to detect changes in your resource configurations and capture these changes as configuration items.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail Config Disable Channel/Recorder</summary>

Detects AWS Config Service disabling channel or recorder

- **Effort:** elementary

</details>

<details>
<summary>AWS CloudTrail Disable MFA</summary>

Detects a user disabling the multi factor authentication mechanism for its account. It could be a sign of malicious activity.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail EC2 CreateKeyPair</summary>

Detects when a key pair is created. Usually, SendSSHPublicKey is used afterwards to push the created key to an EC2 instance in order to be able to establish a connection to that instance.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail EC2 CreateVPC</summary>

Detects when a VPC is created.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail EC2 DeleteKeyPair</summary>

Detects when a specific key pair is deleted. This means the public key was removed from EC2.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail EC2 Enable Serial Console Access</summary>

Detects when the EC2 serial console access feature is enabled. This could abused by some attackers to avoid network detection when accessing to EC2 instances.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail EC2 Instance Connect SendSSHPublicKey</summary>

Detects when an attacker is pushing an SSH Public Key to an EC2 instance. Then he can establish a connection to the console using SSH.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail EC2 Instance Connect SendSerialConsoleSSHPublicKey</summary>

Detects when an attacker is pushing an SSH Public Key to an EC2 instance. Then he can establish a serial connection to the console using SSH.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail EC2 Security Group Modified</summary>

Detects when an AWS EC2 security group has been modified

- **Effort:** master

</details>

<details>
<summary>AWS CloudTrail EC2 Startup Script Changed</summary>

Detects changes to the EC2 instance startup script. The shell script will be executed as root/SYSTEM everytime the specific instances are booted up.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail EC2 Subnet Deleted</summary>

Detects when an attacker is destroying an EC2 subnet.

- **Effort:** master

</details>

<details>
<summary>AWS CloudTrail EC2 VM Export Failure</summary>

Detects attempt to export an AWS EC2 instance. A VM Export might indicate an attempt to extract information from an instance.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail ECS Cluster Deleted</summary>

Detects when an attacker is destroying an AWS ECS Cluster

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail EventBridge Rule Disabled Or Deleted</summary>

Detects when an attacker is trying to evade defenses by deleting or disabling EventBridge rules

- **Effort:** master

</details>

<details>
<summary>AWS CloudTrail GuardDuty Detector Deleted</summary>

Detects when an attacker is trying to evade defenses by deleting a GuardDuty detector

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail GuardDuty Detector Suspended</summary>

Detects the suspension of the GuardDuty service

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail GuardDuty Disruption</summary>

Detects updates of the GuardDuty list of trusted IPs, perhaps to disable security alerts against malicious IPs

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM AWSCompromisedKeyQuarantineV2</summary>

Detects when AWS CloudTrail detected an AWS Access Key that was compromised, and then quarantined by AWS. This could indicate for instance that the private key was found on a GitHub public repository.

- **Effort:** elementary

</details>

<details>
<summary>AWS CloudTrail IAM AddClientIDToOpenIDConnectProvider</summary>

Detects the addition of a Client ID to an existing identity provider that supports OpenID Connect.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM ChangePassword</summary>

Detects when an IAM user wants to change its password.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail IAM CreateOpenIDConnectProvider</summary>

Detects the creation of an IAM entity to describe an identity provider that supports OpenID Connect.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM CreateSAMLProvider</summary>

Detects when an IAM user creates a SAML provider, which could allow third-party connection and therefore could be used by attackers.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM DeleteOpenIDConnectProvider</summary>

Detects the deletion of an IAM entity to describe an identity provider that supports OpenID Connect.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM DeleteSAMLProvider</summary>

Detects when an IAM user deletes a SAML provider, which could be performed by attackers to cover their tracks.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM Failed User Creation</summary>

Detects an attemp to create a user account where the result is an explicit denied.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM Password Policy Updated</summary>

Detects an update to the password policy. This could be an attempt to lower accounts security level.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM Policy Changed</summary>

Detects change on AWS IAM Policy

- **Effort:** master

</details>

<details>
<summary>AWS CloudTrail IAM RemoveClientIDFromOpenIDConnectProvider</summary>

Detects when a Client ID is removed from an identity provider that supports OpenID Connect. Could be used by attackers for sabotage or to cover their tracks.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM UpdateOpenIDConnectProviderThumbprint</summary>

Detects the update of a ThumbPrint from an identity provider that supports OpenID Connect. This could be a sign of an attacker adding a trusted certificate.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail IAM UpdateSAMLProvider</summary>

Detects when an IAM user updates a SAML provider. Attackers could perform that to be stealthy by adding a third-party connection into an existing SAML provider.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail Important Change</summary>

Detects disabling, deleting and updating of a Trail source which could be done by some attackers trying to masquerade their activity.

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail KMS CMK Key Deleted</summary>

Detects when a CMK is deleted or scheduled for deletion

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail RDS Change Master Password</summary>

Detects the change of database master password. It may be a part of data exfiltration.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail RDS DB Cluster/Instance Deleted</summary>

Detects when an attacker is destroying a RDS Cluster or Instance

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail RDS Public DB Restore</summary>

Detects the recovery of a new public database instance from a snapshot. It may be a part of data exfiltration.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail Remove Flow logs</summary>

Detects when an attacker is removing Flow Logs to cover their tracks

- **Effort:** advanced

</details>

<details>
<summary>AWS CloudTrail Root ConsoleLogin</summary>

Detects a login with a root account on AWS portal. It is a best practice to avoid root account usage for daily tasks and to create an IAM admin user.

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail Route 53 Domain Transfer Attempt</summary>

Detects when a request in success or failure is made to transfer a domain name to an other AWS account

- **Effort:** intermediate

</details>

<details>
<summary>AWS CloudTrail Route 53 Domain Transfer Lock Disabled</summary>

Detects when the transfer lock feature is disabled on a domain name handled by AWS Route 53 service.

- **Effort:** elementary

</details>

<details>
<summary>AWS CloudTrail S3 Bucket Replication</summary>

Detects a replication rule being enable for a given S3 bucket: it could provide an attacker a way to exfiltrate data.

- **Effort:** master

</details>

<details>
<summary>AWS Persistence By Creating KeyPair And SecurityGroup</summary>

Attackers can use AWS credentials to create a KeyPair and a SecurityGroup to have continuous access to the AWS account.

- **Effort:** master

</details>

<details>
<summary>AWS Suspicious Discovery Commands</summary>

Attackers often use discovery commands such as DescribeInstances or DescribeSecurityGroups, and many others, to find how an AWS tenant is configured.

- **Effort:** master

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
<summary>Exfiltration Domain</summary>

Detects traffic toward a domain flagged as a possible exfiltration vector.

- **Effort:** master

</details>

<details>
<summary>Login Brute-Force Successful On SentinelOne EDR Management Console</summary>

A user has attempted to login several times (brute-force) on the SentinelOne EDR Management Console and succeeded to login.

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
<summary>Potential RDP Connection To Non-Domain Host</summary>

Detects logons using NTLM to hosts that are potentially not part of the domain using RDP (TermSrv). Event ID 8001 corresponds to outgoing NTLM authentication traffic and TermSrv stands for RDP Terminal Services Server. Check if the contacted host is legitimate. To use this detection rule, enable logging of outbound NTLM authentications on all domain controllers, using the following Group Policy (GPO) - Computer Configuration > Policies > Windows Settings > Security Settings > Local Policies > Security Options > Network security: Restrict NTLM: Outgoing NTLM traffic to remote servers -> Define this policy setting: Audit all.

- **Effort:** master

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
