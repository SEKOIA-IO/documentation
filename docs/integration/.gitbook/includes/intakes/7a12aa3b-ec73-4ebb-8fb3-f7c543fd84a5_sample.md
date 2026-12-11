
### Raw Events Samples

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


{% tabs %}
{% tab title="host_checker_policy_failed" %}
```
id=firewall time="2021-01-28 13:46:08" pri=6 fw=172.16.128.22 vpn=CB2XXPCS02 ivs=Root user=bob realm="host.example.com" roles="VDI-Pulse_User_Role" proto=auth src=198.51.100.79 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT24804: Host Checker policy 'Sekoia_Host Checker' failed on host '198.51.100.79' address '02:00:00:00:00:43' for user 'bob' reason 'Rule-Antivirus_Check:Le logiciel antivirus indiqué dans les exigences de sécurité n'est pas installé.'."
```
{% endtab %}
{% tab title="host_checker_policy_success" %}
```
id=firewall time="2021-01-28 13:46:05" pri=6 fw=172.16.128.22 vpn=CB2XXPCS02 ivs=Root user=alice realm="host.example.com" roles="host.example.com_Role" proto=auth src=198.51.100.78 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT24803: Host Checker policy 'Sekoia_Host Checker' passed on host '198.51.100.78' address '02:00:00:00:00:42' for user 'alice'."
```
{% endtab %}
{% tab title="login_failed" %}
```
id=firewall time="2021-01-28 14:14:04" pri=6 fw=172.16.128.22 vpn=CB2XXPCS02 ivs=Default Network user=bob realm="host.example.com" roles="" proto=auth src=198.51.100.77 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT23457: Login failed using auth server RSA (ACE Server).  Reason: Failed"
```
{% endtab %}
{% tab title="test_event_aut20920" %}
```
id=firewall time="2023-10-17 10:21:15" pri=6 fw=3.4.5.6 vpn=EX023-V6 user=User1 realm="Example" roles="Example_Sales" type=mgmt proto=auth src=1.2.3.4 dst= dstname= sent= rcvd= msg="AUT20920: Connection from IP 1.2.3.4 not authenticated yet (URL=/cgi/pal?tm=26&key=1234567890)"

```
{% endtab %}
{% tab title="test_event_aut23278" %}
```
id=firewall time="2025-09-29 07:44:12" pri=6 fw=1.2.3.4 vpn=VPN-TEST ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="" sessionID="" proto= src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT23278: Host Checker realm restrictions successfully passed for john.doe@company.fr/host.example.com , with certificate 'serialNumber=11111111-1111-1111-1111-111111111111, GN=John, SN=DOE, CN=DOE John, OU=0002 111111111, organizationIdentifier=IDFR-111111111, O=ORGA, C=FR'"
```
{% endtab %}
{% tab title="test_event_aut24326" %}
```
id=firewall time="2025-09-29 07:44:12" pri=6 fw=1.2.3.4 vpn=VPN-TEST ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="" sessionID="" proto=auth src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="AUT24326: Primary authentication successful for john.doe@company.fr/DomainName from 1.2.3.4"
```
{% endtab %}
{% tab title="test_event_aut24327" %}
```
id=firewall time="2026-11-08 09:12:31" pri=6 fw=192.0.2.22 vpn=VPN01 ivs=Default Network user=jdoe realm="example.com" roles="" proto=auth src=198.51.100.77 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT24327: Primary authentication failed for jdoe/example.com from 198.51.100.77"
```
{% endtab %}
{% tab title="test_event_aut24414" %}
```
id=firewall time="2025-09-29 07:44:12" pri=6 fw=1.2.3.4 vpn=VPN-NAME ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test-Integration" sessionID="1111111111" proto=auth src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="AUT24414: Agent login succeeded for john.doe@company.fr/host.example.com (session:User1) from 1.2.3.4 with Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437."
```
{% endtab %}
{% tab title="test_event_aut24604" %}
```
id=firewall time="2023-10-17 10:21:14" pri=4 fw=3.4.5.6 vpn=EX023-V6 user=System realm="" roles="" type=mgmt proto= src=1.2.3.4 dst= dstname= sent= rcvd= msg="AUT24604: SSL negotiation failed while client at source IP '1.2.3.4' was trying to connect to '5.6.7.8'. Reason: 'sslv3 alert bad certificate'"


```
{% endtab %}
{% tab title="test_event_aut30836" %}
```
id=firewall time="2026-11-08 09:12:31" pri=6 fw=192.0.2.22 vpn=VPN01 ivs=Default Network user=jdoe realm="example.com" roles="" proto=auth src=198.51.100.77 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT30836: Authentication failure for AD server 'AD_EXAMPLE': specified account does not exist"#015
```
{% endtab %}
{% tab title="test_event_aut31985" %}
```
id=firewall time="2026-11-08 09:12:31" pri=6 fw=192.0.2.22 vpn=VPN01 ivs=Default Network user=jdoe realm="example.com" roles="" proto=auth src=198.51.100.77 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT31985: Login failed for 'Primary' authentication using auth server 'AD_EXAMPLE' ('Active Directory').  Reason: 'Invalid Credentials'"
```
{% endtab %}
{% tab title="test_event_aut32033" %}
```
id=firewall time="2025-09-29 07:44:12" pri=6 fw=1.2.3.4 vpn=VPN-NAME ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test-integration" sessionID="1111111111" proto=auth src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="AUT32033: Session created for user: [john.doe@company.fr/host.example.com] from [1.2.3.4] with primary auth-server type: [Certificate Server], primary auth-server name: [CertServerAuthServer], secondary auth-server type: [], secondary auth-servername: [], secondary auth-server user: [], mac-address: [02:00:00:00:00:44]."
```
{% endtab %}
{% tab title="test_event_aut32051" %}
```
id=firewall time="2025-09-29 07:44:19" pri=6 fw=10.253.17.22 vpn=VPN-TEST ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test_integration" sessionID="1111111111" proto=auth src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="AUT32051: Established connection with type: [ESP]"
```
{% endtab %}
{% tab title="test_event_lic30499" %}
```
id=firewall time="2023-10-17 18:18:12" pri=6 fw=3.4.5.6 vpn=EX023-V6 ivs=Root user=System realm="" roles="" type=mgmt proto= src=1.2.3.4 dst= dstname= sent= rcvd= msg="LIC30499: Leased 0 units of 'Virtual CPUs' from 1.2.3.4 - reserved: 0 maximum: 0 incremental quantum: 0"

```
{% endtab %}
{% tab title="test_event_nwc23464_001" %}
```
id=firewall time="2025-09-29 07:44:12" pri=6 fw=1.2.3.4 vpn=VPN-NAME ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test-integration" sessionID="1111111111" proto= src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="NWC23464: VPN Tunneling: Session started for user  (session:User1) with IPv4 address 5.6.7.8, hostname HOSTNAME"
```
{% endtab %}
{% tab title="test_event_nwc23464_002" %}
```
id=firewall time="2026-09-22 07:38:14" pri=6 fw=203.0.113.26 vpn=ISA8000V-CID ivs=Default Network user=test.user@example.org realm="host.example.com" roles="Role_TEST_Integration" sessionID="4b8c853c05" proto= src=198.51.100.111 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 11) Pulse/22.8.1.31437" duration= msg="NWC23464: VPN Tunneling: Session started for user  (session:User1) with IPv4 address 192.0.2.40, hostname host.example.com"
```
{% endtab %}
{% tab title="test_event_nwc23464_003" %}
```
id=firewall time="2026-09-22 07:38:14" pri=6 fw=203.0.113.26 vpn=ISA8000V-CID ivs=Default Network user=test.user@example.org realm="host.example.com" roles="Role_NET_Admin" sessionID="4b8c853c05" proto= src=198.51.100.111 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 11) Pulse/22.8.1.31437 NEUX" duration= msg="NWC23464: VPN Tunneling: Session started for user (session: User1) with IPv4 address 192.0.2.161, hostname host-01.example.org"
```
{% endtab %}
{% tab title="test_event_nwc23464_004" %}
```
id=firewall time="2026-09-22 07:38:14" pri=6 fw=203.0.113.26 vpn=ISA8000V-CID ivs=Default Network user=clara.morin@example.org realm="host.example.com" roles="Role_NET_Admin" sessionID="4b8c853c05" proto= src=198.51.100.111 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 11) Pulse/22.8.1.31437 NEUX" duration= msg="NWC23464: VPN Tunneling: Session started for user (session:User1) with IPv4 address 192.0.2.161, hostname host-01.example.org"
```
{% endtab %}
{% tab title="test_event_nwc23508_001" %}
```
id=firewall time="2025-09-29 09:20:20" pri=6 fw=10.20.30.40 vpn=VPN-TEST-INTEGRATION ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test_integration" sessionID="1111111111" proto= src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="NWC23508: Key Exchange number 7 occurred for user with NCIP 1.2.3.4 "
```
{% endtab %}
{% tab title="test_event_nwc23508_002" %}
```
id=firewall time="2025-09-29 08:00:19" pri=6 fw=1.2.3.4 vpn=VPN-TEST ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test_integration" sessionID="1111111111" proto= src=5.6.7.8 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="NWC23508: Key Exchange number 2 occurred for user with NCIP 10.20.30.40 "
```
{% endtab %}
{% tab title="test_event_nwc23508_003" %}
```
id=firewall time="2026-09-22 08:00:21" pri=6 fw=203.0.113.26 vpn=ISA8000V-CID ivs=Default Network user=marie.dupont@example.org realm="host.example.com" roles="Role_NET" sessionID="00736f17ac" proto= src=198.51.100.142 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 11) Pulse/22.8.1.31437" duration= msg="NWC23508: Key Exchange number 4 occurred for user with NCIP 192.0.2.209 "
```
{% endtab %}
{% tab title="test_event_nwc30477" %}
```
id=firewall time="2025-09-29 07:44:19" pri=6 fw=1.2.3.4 vpn=VPN-NAME ivs=Default Network user=john.doe@company.fr realm="host.example.com" roles="Role_Test-integration" sessionID="1111111111" proto= src=1.2.3.4 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="Pulse-Secure/22.8.1.31437 (Windows 10) Pulse/22.8.1.31437" duration= msg="NWC30477: VPN Tunneling: User with IP 5.6.7.8 connected with ESP transport mode. "
```
{% endtab %}
{% tab title="test_event_sys20704" %}
```
id=firewall time="2023-10-17 10:19:03" pri=0 fw=3.4.5.6 vpn=EX023-V6 user=System realm="" roles="" type=mgmt proto= src=1.2.3.4 dst= dstname= sent= rcvd= msg="SYS20704: Sending iveLogNearlyFull [ logFullPercent='93' logName='event' ] SNMP trap to 5.6.7.8:162"

```
{% endtab %}
{% tab title="test_event_sys31231" %}
```
id=firewall time="2023-10-17 18:18:16" pri=6 fw=3.4.5.6 vpn=EX023-V6 ivs=Default Network user=System realm="" roles="" type=mgmt proto= src=1.2.3.4 dst= dstname= sent= rcvd= msg="SYS31231: Successfully executed 'Post Settings Request'."

```
{% endtab %}
{% tab title="test_event_sys31437" %}
```
id=firewall time="2024-01-12 23:00:22" pri=6 fw=8.8.8.8 vpn=EX023-V6 user=System realm="" roles="" type=mgmt proto= src=1.2.3.4 dst= dstname= sent= rcvd= msg="SYS31437: Successful syslog connection to peer: '3.4.5.6'"
```
{% endtab %}
{% tab title="test_event_sys32083" %}
```
id=firewall time="2023-10-17 10:14:05" pri=6 fw=3.4.5.6 vpn=EX023-V6 user=System realm="" roles="" type=mgmt proto= src=1.2.3.4 dst= dstname= sent= rcvd= msg="SYS32083: LMDB shards usage stats shard: 0:1%   1:1%   2:1%   3:1%   4:1%   5:1%   6:1%   7:1%   8:1%   9:1%   a:1%   b:1%   c:1%   d:1%   e:1%   f:1%   "

```
{% endtab %}
{% tab title="unauthenticated_request" %}
```
id=firewall time="2021-03-04 17:05:15" pri=6 fw=172.16.128.22 vpn=CB2XXPCS02 ivs=Default Network user=System realm="" roles="" proto= src=198.51.100.80 dst= dstname= type=vpn op= arg="" result= sent= rcvd= agent="" duration= msg="AUT31556: Unauthenticated request url /dana/js?prot=1&svc=4 came from IP 93.19.66.118."
```
{% endtab %}
{% endtabs %}
