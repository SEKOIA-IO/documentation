
### Raw Events Samples

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


{% tabs %}
{% tab title="AgentAntiMalware" %}
```
CEF:0|Trend Micro|Deep Security Agent|<Agent version>|4000000|Eicar_test_file|6|cn1=1 cn1Label=Host ID dvchost=hostname cn2=205 cn2Label=Quarantine File Size cs6=ContainerImageName | ContainerName | ContainerID cs6Label=Container filePath=C:\Users\TestUser\Desktop\eicar.exe act=Delete result=Delete msg=Realtime TrendMicroDsMalwareTarget=N/A TrendMicroDsMalwareTargetType=N/A TrendMicroDsFileMD5=44D88612FEA8A8F36DE82E1278ABB02F TrendMicroDsFileSHA1=3395856CE81F2B7382DEE72602F798B642F14140 TrendMicroDsFileSHA256=275A021BBFB6489E54D471899F7DB9D1663FC695EC2FE2A2C4538AABF651FD0F TrendMicroDsDetectionConfidence=95 TrendMicroDsRelevantDetectionNames=Ransom_CERBER.BZC;Ransom_CERBER.C;Ransom_CRYPNISCA.SM
```
{% endtab %}
{% tab title="ApacheDOS" %}
```
CEF:0|Trend Micro|Deep Security Agent|20.0.677|1011466|Apache HTTP Server 'mod_sed' Denial Of Service Vulnerability (CVE-2022-30522)|6|cn1=318 cn1Label=Host ID dvchost=host.example.com TrendMicroDsTenant=Primary TrendMicroDsTenantId=0 dmac=22:22:22:22:22:22 smac=02:00:00:00:00:31 TrendMicroDsFrameType=IP src=2.2.2.2 dst=1.1.1.1 in=0 cs3=DF 0 cs3Label=Fragmentation Bits proto=TCP spt=58407 dpt=443 cs2=ACK cs2Label=TCP Flags cnt=2 act=IDS:Reset cn3=0 cn3Label=DPI Packet Position cs5=0 cs5Label=DPI Stream Position  cs1="CVE-2022-30522" cs1Label=DPI Note cs6=0 cs6Label=DPI Flags


```
{% endtab %}
{% tab title="ApplicationControl" %}
```
CEF:0|Trend Micro|Deep Security Agent|10.2.229|6001200|AppControl detectOnly|6|cn1=202 cn1Label=Host ID dvc=192.168.33.128 TrendMicroDsTenant=Primary TrendMicroDsTenantId=0 fileHash=80D4AC182F97D2AB48EE4310AC51DA5974167C596D133D64A83107B9069745E0 suser=root suid=0 act=detectOnly filePath=/home/user1/Desktop/Directory1//heartbeatSync.sh fsize=20 aggregationType=0 repeatCount=1 cs1=notWhitelisted cs1Label=actionReason cs2=0CC9713BA896193A527213D9C94892D41797EB7C cs2Label=sha1 cs3=7EA8EF10BEB2E9876D4D7F7E5A46CF8D cs3Label=md5
```
{% endtab %}
{% tab title="DeviceControl" %}
```
CEF:0|Trend Micro|Deep Security Agent|50.0.1063|7000000|Device Control DeviceControl|6|cn1=1 cn1Label=Host ID dvchost=host.example.com TrendMicroDsTenant=tenantName TrendMicroDsTenantId=1 device=deviceName processName=processName1 fileName=/tmp/some_path2 vendor=vendorName serial=aaaa-bbbb-cccc model=modelName computerName=computerName domainName=computerDomain deviceType=0 permission=0
```
{% endtab %}
{% tab title="FirewallEventLog" %}
```
CEF:0|Trend Micro|Deep Security Agent|<Agent version>|20|Log for TCP Port 80|0|cn1=1 cn1Label=Host ID dvc=hostname act=Log dmac=02:00:00:00:00:63 smac=02:00:00:00:00:62 TrendMicroDsFrameType=IP src=192.168.126.150 dst=198.51.100.147 out=1019 cs3=DF MF cs3Label=Fragmentation Bits proto=TCP spt=49617 dpt=80 cs2=0x00 ACK PSH cs2Label=TCP Flags cnt=1 TrendMicroDsPacketData=AFB...
```
{% endtab %}
{% tab title="IntegrityMonitoring" %}
```
CEF:0|Trend Micro|Deep Security Agent|<Agent version>|30|New Integrity Monitoring Rule|6|cn1=1 cn1Label=Host ID dvchost=hostname act=updated filePath=c:\windows\message.dll suser=admin sproc=C:\Windows\System32\notepad.exe msg=lastModified,sha1,size
```
{% endtab %}
{% tab title="IntrusionPrevention" %}
```
CEF:0|Trend Micro|Deep Security Agent|<Agent version>|1001111|Test Intrusion Prevention Rule|3|cn1=1 cn1Label=Host ID dvchost=hostname dmac=02:00:00:00:00:63 smac=02:00:00:00:00:62 TrendMicroDsFrameType=IP src=192.168.126.150 dst=198.51.100.146 out=1093 cs3=DF MF cs3Label=Fragmentation Bits proto=TCP spt=49786 dpt=80 cs2=0x00 ACK PSH cs2Label=TCP Flags cnt=1 act=IDS:Reset cn3=10 cn3Label=Intrusion Prevention Packet Position cs5=10 cs5Label=Intrusion Prevention Stream Position cs6=8 cs6Label=Intrusion Prevention Flags TrendMicroDsPacketData=R0VUIC9zP3...
```
{% endtab %}
{% tab title="LogInspection" %}
```
CEF:0|Trend Micro|Deep Security Agent|<Agent version>|3002795|Microsoft Windows Events|8|cn1=1 cn1Label=Host ID dvchost=hostname cs1Label=LI Description cs1=Multiple Windows Logon Failures fname=Security src=127.0.0.1 duser=User1 shost=host.example.com msg=WinEvtLog Security: AUDIT_FAILURE(4625): Microsoft-Windows-Security-Auditing: User1: no domain: host.example.com: An account failed to log on. Subject: ..
```
{% endtab %}
{% tab title="SystemEventLog" %}
```
CEF:0|Trend Micro|Workload Security Manager|<Workload Security version>|600|User Signed In|3|src=10.52.116.160 suser=admin target=admin msg=User signed in from 2001:db8::5
```
{% endtab %}
{% tab title="WebReputation" %}
```
CEF:0|Trend Micro|Deep Security Agent|<Agent version>|5000000|WebReputation|5|cn1=1 cn1Label=Host ID dvchost=hostname request=host.example.com msg=Blocked By Admin
```
{% endtab %}
{% tab title="test_log_inspection_4625_unknown_user" %}
```
CEF:0|Trend Micro|Deep Security Agent|20.0.1|3002795|Microsoft Windows Events|8|cn1=1 cn1Label=Host ID dvchost=host.example.com cs1Label=LI Description cs1=ATTACK T1110: Multiple Windows Logon Failures fname=Security src=192.0.2.10 duser=user1 shost=host.example.com msg=WinEvtLog: Security: AUDIT_FAILURE(4625): Microsoft-Windows-Security-Auditing: (no user): no domain: host.example.com: An account failed to log on. Subject: Security ID: S-1-0-0 Account Name: - Account Domain: - Logon ID: 0x0 Logon Type: 3 Account For Which Logon Failed: Security ID: S-1-0-0 Account Name: user1 Account Domain: Failure Information: Failure Reason: Unknown user name or bad password. Status: 0xC000006D Sub Status: 0xC0000064 Process Information: Caller Process ID: 0x0 Caller Process Name: - Network Information: Workstation Name: - Source Network Address: 203.0.113.5 Source Port: 0 Detailed Authentication Information: Logon Process: NtLmSsp Authentication Package: NTLM Transited Services: - Package Name (NTLM only): - Key Length: 0
```
{% endtab %}
{% tab title="test_log_inspection_4771" %}
```
CEF:0|Trend Micro|Deep Security Agent|20.0.1|3002795|Microsoft Windows Events|8|cn1=1 cn1Label=Host ID dvchost=host.example.com cs1Label=LI Description cs1=ATTACK T1110: Multiple Windows Logon Failures fname=Security src=192.0.2.10 duser=user1 shost=host.example.com msg=WinEvtLog: Security: AUDIT_FAILURE(4771): Microsoft-Windows-Security-Auditing: (no user): no domain: host.example.com: Kerberos pre-authentication failed. Account Information: Security ID: S-1-5-21-1111111111-2222222222-3333333333-1001 Account Name: user1 Service Information: Service Name: krbtgt/EXAMPLE Network Information: Client Address: ::ffff:203.0.113.5 Client Port: 51234 Additional Information: Ticket Options: 0x40810010 Failure Code: 0x18 Pre-Authentication Type: 2
```
{% endtab %}
{% tab title="test_log_inspection_4776" %}
```
CEF:0|Trend Micro|Deep Security Agent|20.0.1|3002795|Microsoft Windows Events|8|cn1=1 cn1Label=Host ID dvchost=host.example.com cs1Label=LI Description cs1=ATTACK T1110: Multiple Windows Logon Failures fname=Security src=192.0.2.10 duser=user1 shost=host.example.com msg=WinEvtLog: Security: AUDIT_FAILURE(4776): Microsoft-Windows-Security-Auditing: (no user): no domain: host.example.com: The computer attempted to validate the credentials for an account. Authentication Package: MICROSOFT_AUTHENTICATION_PACKAGE_V1_0 Logon Account: user1 Source Workstation: host.example.com Error Code: 0xC000006A
```
{% endtab %}
{% endtabs %}
