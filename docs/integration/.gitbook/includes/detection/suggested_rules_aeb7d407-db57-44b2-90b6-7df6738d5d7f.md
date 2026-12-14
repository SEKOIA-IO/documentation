### Related Built-in Rules

The following Sekoia.io built-in rules match the intake **FreeRADIUS**. This documentation is updated automatically and is based solely on the fields used by the intake which are checked against our rules. This means that some rules will be listed but might not be relevant with the intake.

[SEKOIA.IO x FreeRADIUS on ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/#layerURL=https%3A%2F%2Fraw.githubusercontent.com%2FSEKOIA-IO%2Fdocumentation%2Fmain%2F_shared_content%2Foperations_center%2Fdetection%2Fgenerated%2Fattack_aeb7d407-db57-44b2-90b6-7df6738d5d7f_do_not_edit_manually.json)
<details>
<summary>Cryptomining</summary>

Detection of domain names potentially related to cryptomining activities.

- **Effort:** master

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
<summary>FreeRADIUS Failed Authentication</summary>

A failed authentication was logged by FreeRADIUS 

- **Effort:** advanced

</details>

<details>
<summary>Login Brute-Force On FreeRadius</summary>

A user has attempted to login several times (brute-force) with error then one success.

- **Effort:** intermediate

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
<summary>Sign-In Via Known AiTM Phishing Kit</summary>

Detects a sign-in attempt from an IP address belonging to a known adversary-in-the-middle phishing kit.

- **Effort:** elementary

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
