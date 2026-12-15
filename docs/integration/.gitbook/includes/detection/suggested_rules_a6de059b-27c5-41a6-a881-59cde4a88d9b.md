### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **BeyondTrust PRA Vault Account Activity [BETA]**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x BeyondTrust PRA Vault Account Activity [BETA] on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_a6de059b-27c5-41a6-a881-59cde4a88d9b_do_not_edit_manually.json)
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
<summary>Computer Account Deleted</summary>

Detects computer account deletion.

- **Effort:** master

</details>

<details>
<summary>Domain Trust Created Or Removed</summary>

A trust was created or removed to a domain. An attacker could perform that in order to do lateral movement easily between domains or shutdown the ability of two domains to communicate.

- **Effort:** advanced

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
<summary>User Account Created</summary>

Detects user creation on windows servers, which shouldn't happen in an Active Directory environment. Apply this on your windows server logs and not on your DC logs. One default account `defaultuser0` is excluded as only used during Windows set-up. This detection use Security Event ID 4720. 

- **Effort:** master

</details>

<details>
<summary>User Account Deleted</summary>

Detects local user deletion

- **Effort:** master

</details>
