### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **Bitwarden Event Logs**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x Bitwarden Event Logs on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_c9aba2bc-245e-4c66-b3fd-9bf1546bb1e8_do_not_edit_manually.json){ .md-button }
??? abstract "Account Added To A Security Enabled Group"
    
    Detection in order to investigate who has added a specific Domain User in Domain Admins or Group Policy Creator Owners (Security event 4728)
    
    - **Effort:** master

??? abstract "Account Removed From A Security Enabled Group"
    
    Detection in order to investigate who has removed a specific Domain User in Domain Admins or Group Policy Creator Owners (Security event 4729)
    
    - **Effort:** master

??? abstract "Bitwarden Failed Two-Step Login"
    
    Detects a login that failed at the two-step login step (EventType 1006). The master password was correct, so the password may be known by an attacker who is now blocked by the second factor. False positives are possible when a user mistypes a code or uses an expired one.
    
    - **Effort:** master

??? abstract "Bitwarden Individual Vault Exported"
    
    Detects a member of the organization exporting their individual vault (EventType 1007). The export file contains all of the user's credentials in a readable or password-protected form and can be used to take credentials outside of Bitwarden. False positives are possible when a user makes a personal backup or migrates to another client.
    
    - **Effort:** master

??? abstract "Bitwarden Organization Policy Updated"
    
    Detects a change of an organization policy (EventType 1700), such as two-step login enforcement, master password requirements, vault export restriction or single organization. Weakening these policies is a way to lower the security of the whole organization. The event does not say which policy changed; check it in the Bitwarden admin console. False positives are expected during legitimate administration.
    
    - **Effort:** master

??? abstract "Bitwarden Organization Vault Exported"
    
    Detects an export of the organization vault (EventType 1602). An export writes every shared credential the user can access to a local file, which is a common way to steal passwords at scale before leaving the company or after an account takeover. False positives are possible when administrators make planned backups or migrations; check the user and the source IP.
    
    - **Effort:** master

??? abstract "Bitwarden Organization Vault Purged"
    
    Detects a purge of the organization vault (EventType 1601), which permanently deletes all items and collections owned by the organization. This is a destructive action that is very rarely legitimate in production and may indicate sabotage by a compromised or malicious owner.
    
    - **Effort:** master

??? abstract "Computer Account Deleted"
    
    Detects computer account deletion.
    
    - **Effort:** master

??? abstract "Cryptomining"
    
    Detection of domain names potentially related to cryptomining activities.
    
    - **Effort:** master

??? abstract "Domain Trust Created Or Removed"
    
    A trust was created or removed to a domain. An attacker could perform that in order to do lateral movement easily between domains or shutdown the ability of two domains to communicate.
    
    - **Effort:** advanced

??? abstract "Dynamic DNS Contacted"
    
    Detect communication with dynamic dns domain. This kind of domain is often used by attackers. This rule can trigger false positive in non-controlled environment because dynamic dns is not always malicious.
    
    - **Effort:** master

??? abstract "Exfiltration Domain"
    
    Detects traffic toward a domain flagged as a possible exfiltration vector.
    
    - **Effort:** master

??? abstract "Impacket Addcomputer"
    
    Detects suspicious computer account creation based on impacket default pattern
    
    - **Effort:** intermediate

??? abstract "Mass User And Computer Account Deleted"
    
    Detects when mutiple user and computer accounts are deleted in a short time.
    
    - **Effort:** master

??? abstract "Password Change On Directory Service Restore Mode (DSRM) Account"
    
    The Directory Service Restore Mode (DSRM) account is a local administrator account on Domain Controllers. Attackers may change the password to gain persistence.
    
    - **Effort:** intermediate

??? abstract "Possible Replay Attack"
    
    This event can be a sign of Kerberos replay attack or, among other things, network device configuration or routing problems.
    
    - **Effort:** master

??? abstract "Remote Access Tool Domain"
    
    Detects traffic toward a domain flagged as a Remote Administration Tool (RAT).
    
    - **Effort:** master

??? abstract "SEKOIA.IO Intelligence Feed"
    
    Detect threats based on indicators of compromise (IOCs) collected by SEKOIA's Threat and Detection Research team.
    
    - **Effort:** elementary

??? abstract "Sekoia.io EICAR Detection"
    
    Detects observables in Sekoia.io CTI tagged as EICAR, which are fake samples meant to test detection.
    
    - **Effort:** master

??? abstract "Sign-In Via Known AiTM Phishing Kit"
    
    Detects a sign-in attempt from an IP address belonging to a known adversary-in-the-middle phishing kit.
    
    - **Effort:** elementary

??? abstract "TOR Usage Generic Rule"
    
    Detects TOR usage globally, whether the IP is a destination or source. TOR is short for The Onion Router, and it gets its name from how it works. TOR intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.
    
    - **Effort:** master

??? abstract "User Account Created"
    
    Detects user creation on windows servers, which shouldn't happen in an Active Directory environment. Apply this on your windows server logs and not on your DC logs. One default account `defaultuser0` is excluded as only used during Windows set-up. This detection use Security Event ID 4720. 
    
    - **Effort:** master

??? abstract "User Account Deleted"
    
    Detects local user deletion
    
    - **Effort:** master
