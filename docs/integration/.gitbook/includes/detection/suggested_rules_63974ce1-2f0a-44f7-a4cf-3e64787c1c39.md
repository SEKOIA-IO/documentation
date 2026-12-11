### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **Microsoft IIS**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x Microsoft IIS on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_63974ce1-2f0a-44f7-a4cf-3e64787c1c39_do_not_edit_manually.json)
<details>
<summary>Cryptomining</summary>

Detection of domain names potentially related to cryptomining activities.

- **Effort:** master

</details>

<details>
<summary>Discord Suspicious Download</summary>

Discord is a messaging application. It allows users to create their own communities to share messages and attachments. Those attachments have little to no overview and can be downloaded by almost anyone, which has been abused by attackers to host malicious payloads.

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
<summary>Koadic MSHTML Command</summary>

Detects Koadic payload using MSHTML module

- **Effort:** intermediate

</details>

<details>
<summary>Potential Azure AD Phishing Page (Adversary-in-the-Middle)</summary>

Detects an HTTP request to an URL typical of the Azure AD authentication flow, but towards a domain that is not one the legitimate Microsoft domains used for Azure AD authentication.

- **Effort:** intermediate

</details>

<details>
<summary>Remote Access Tool Domain</summary>

Detects traffic toward a domain flagged as a Remote Administration Tool (RAT).

- **Effort:** master

</details>

<details>
<summary>Sekoia.io EICAR Detection</summary>

Detects observables in Sekoia.io CTI tagged as EICAR, which are fake samples meant to test detection.

- **Effort:** master

</details>

<details>
<summary>TOR Usage Generic Rule</summary>

Detects TOR usage globally, whether the IP is a destination or source. TOR is short for The Onion Router, and it gets its name from how it works. TOR intercepts the network traffic from one or more apps on user’s computer, usually the user web browser, and shuffles it through a number of randomly-chosen computers before passing it on to its destination. This disguises user location, and makes it harder for servers to pick him/her out on repeat visits, or to tie together separate visits to different sites, this making tracking and surveillance more difficult. Before a network packet starts its journey, user’s computer chooses a random list of relays and repeatedly encrypts the data in multiple layers, like an onion. Each relay knows only enough to strip off the outermost layer of encryption, before passing what’s left on to the next relay in the list.

- **Effort:** master

</details>
