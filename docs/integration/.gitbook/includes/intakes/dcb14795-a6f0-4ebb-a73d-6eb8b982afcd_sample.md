
### Raw Events Samples

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


{% tabs %}
{% tab title="connexion1" %}
```
Connexion au portail web org:example, user:jdoe@example.com, ip:1.2.3.4
```
{% endtab %}
{% tab title="connexion2" %}
```
Connexion d'un plugin utilisateur org:example, user:jdoe@example.com, ip:1.2.3.4
```
{% endtab %}
{% tab title="connexion3" %}
```
Connexion au portail web org:example, user:user1@example.com, ip:1.1.1.1
```
{% endtab %}
{% tab title="connexion4" %}
```
Connexion d&#39;une passerelle org:example, user:@local, ip:1.1.1.1
```
{% endtab %}
{% tab title="deconnexion1" %}
```
Déconnexion du portail web org:example, user:jdoe@EXAMPLE, ip:1.2.3.4
```
{% endtab %}
{% tab title="deconnexion2" %}
```
Déconnexion d'un plugin utilisateur org:example, user:jdoe@example.com, ip:10.48.178.33
```
{% endtab %}
{% tab title="deconnexion3" %}
```
Déconnexion du portail web org:example, user:user1@example.com, ip:1.1.1.1
```
{% endtab %}
{% tab title="deconnexion4" %}
```
D&#233;connexion d&#39;une passerelle org:example, user:@local, ip:1.1.1.1
```
{% endtab %}
{% tab title="echec1" %}
```
Echec de la connexion &#224; la console d&#39;administration org:example, user:user1@example, ip:1.1.1.1 17b82585-3f88-4500-baf4-bb95ca7c3344
```
{% endtab %}
{% tab title="fermeture1" %}
```
Fermeture d'une application SSH (Secure Shell) : MultiTOTOAPP org:example, user:user1@example.com, ip:1.1.1.1
```
{% endtab %}
{% tab title="lancement1" %}
```
Lancement d'une application Web : MultiTOTOAPP org:example, user:user1@example.com, ip:1.1.1.1
```
{% endtab %}
{% tab title="process1" %}
```
Fermeture d'une application  RDS  : DETECTION CENTRAL (RDP) AGENT CLIENT org:example, user:jdoe@EXAMPLE, ip:1.2.3.4
```
{% endtab %}
{% tab title="process2" %}
```
Lancement d'une application RDS  : DETECTION CENTRAL (RDP) AGENT CLIENT org:example, user:jdoe@EXAMPLE, ip:1.2.3.4
```
{% endtab %}
{% tab title="recording_test" %}
```
Recording in progress user1@example.com
```
{% endtab %}
{% tab title="session" %}
```
Echec de la connexion au portail web : erreur d'authentification d'un utilisateur org:example, user:jdoe@EXAMPLE, ip:1.2.3.4
```
{% endtab %}
{% tab title="user_first_new_process" %}
```
johndoe@example.com New process: "C:\Windows\System32\RuntimeBroker.exe"
```
{% endtab %}
{% tab title="user_first_other_1" %}
```
john.doe@example.com SSO idle saved.
```
{% endtab %}
{% tab title="user_first_other_2" %}
```
john.doe@example.com SSO Window closed: "G:\ - TreeSize Professional"
```
{% endtab %}
{% tab title="user_first_other_3" %}
```
john.doe@example.com SSO key sequence :"<BACK<BACK"
```
{% endtab %}
{% tab title="user_first_process_end_1" %}
```
johndoe@example.com Process end: "dllhost.exe"
```
{% endtab %}
{% tab title="user_first_process_end_2" %}
```
johndoe@example.com Process end: "backgroundTaskHost.exe"
```
{% endtab %}
{% endtabs %}
