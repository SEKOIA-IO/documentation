
### Raw Events Samples

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


{% tabs %}
{% tab title="test_ad_connector_1" %}
```
0003360952 1 0 2025-05-07 14:27:57.047 +02:00 0051005548 25002 INFO  AD-Connector: ISE server TGT refresh succeeded,  AD-Account-Name=JOHNDOE$@EXAMPLE.LOCAL, AD-Domain=EXAMPLE.LOCAL, AD-Log-Id=1234567890/1234567,
```
{% endtab %}
{% tab title="test_admin_and_oper_audit_1" %}
```
0003901877 1 0 2025-05-07 14:29:46.982 +02:00 0723317473 61026 NOTICE EAP-TLS: Shutdown secure connection with TLS peer, ConfigVersionId=360, PeerAddress=AA-BB-CC-DD-EE-FF, PeerName=CN=example.com, UniqueConnectionIdentifier =2ce4ef7a-0575-482b-8ed5-b3b068e873a1, ShutdownReason =ClosedByISE,
```
{% endtab %}
{% tab title="test_admin_auth_failed" %}
```
CISE_Administrative_and_Operational_Audit 0026935732 1 0 2025-10-23 14:26:49.538 +02:00 0264007760 51000 NOTICE Administrator-Login: Administrator authentication failed, ConfigVersionId=118, AdminInterface=GUI, AdminIPAddress=1.2.3.4, AdminName=jdoe, OperationMessageText=Authentication failed due to invalid user or password\, or account is disabled/locked,
```
{% endtab %}
{% tab title="test_authentication" %}
```
0001514749 7 3  SelectedAuthenticationIdentityStores=Internal Endpoints, AuthenticationStatus=AuthenticationPassed, NetworkDeviceGroups=Location#All Locations#H7, NetworkDeviceGroups=Device Type#All Device Types#Cisco_3650, NetworkDeviceGroups=Groupe Imprimantes#Groupe Imprimantes, NetworkDeviceGroups=APs Indoor ou Outdoor#Groupe APs, IdentityPolicyMatchedRule=Dot1X, AuthorizationPolicyMatchedRule=Some rule, EapTunnel=EAP-FAST, EapAuthentication=EAP-MSCHAPv2, cisco-av-pair=AuthenticationIdentityStore=AD1, cisco-av-pair=FQSubjectName=000000-000-0000-00000000000#host/test, cisco-av-pair=UniqueSubjectID=XXXXXXXXXXXXXXXXXXXXX, CPMSessionID=TestSessionId, EndPointMACAddress=02:00:00:00:00:00, PostureAssessmentStatus=NotApplicable, EndPointMatchedProfile=Unknown, EapChainingResult=User failed and machine succeeded, ISEPolicySetName=WIRELESS_1X_DFS, IdentitySelectionMatchedRule=Dot1X,#015
```
{% endtab %}
{% tab title="test_authentication_failed" %}
```
0000248509 3 0 2025-02-18 14:34:01.264 +01:00 0005365098 5400 NOTICE Failed-Attempt: Authentication failed, ConfigVersionId=88, Device IP Address=3.4.5.6, Device Port=53874, DestinationIPAddress=5.6.7.8, DestinationPort=1812, RadiusPacketType=AccessRequest, UserName=john.doe, Protocol=Radius, NetworkDeviceName=WLAN, User-Name=john.doe, NAS-IP-Address=2.3.4.5, NAS-Port=1656127488, Called-Station-ID=1.2.3.4, Calling-Station-ID=192.0.2.1, NAS-Port-Type=Virtual, Tunnel-Client-Endpoint=(tag=0) 192.0.2.1, cisco-av-pair=mdm-tlv=device-platform=win, cisco-av-pair=mdm-tlv=device-mac=61-05-38-5c-f8-bd, cisco-av-pair=mdm-tlv=device-platform-version=10.0.26100 , cisco-av-pair=mdm-tlv=device-public-mac=61-05-38-5c-f8-bd, cisco-av-pair=mdm-tlv=device-type=Default string Default string, cisco-av-pair=mdm-tlv=ac-user-agent=AnyConnect Windows 4.6.03049,
```
{% endtab %}
{% tab title="test_authentication_with_username" %}
```
Dec  9 17:30:23 example CISE_Passed_Authentications 0000453439 1 0 2025-12-09 17:30:23.365 +01:00 0007121364 5200 NOTICE Passed-Authentication: Authentication succeeded, ConfigVersionId=10, Device IP Address=1.2.3.4, DestinationIPAddress=5.6.7.8, DestinationPort=1812, UserName=JOHNDOE$@example.local, Protocol=Radius, NetworkDeviceName=DEVICE_NAME, User-Name=host/JOHNDOE.example.com, NAS-IP-Address=1.2.3.4, NAS-Port=1, Service-Type=Framed, Framed-MTU=1400, State=64CPMSessionID=abc12345;36SessionID=example/111111111/222222;, Called-Station-ID=02-00-00-00-00-01:InterneTLS, Calling-Station-ID=02-00-00-00-00-02, NAS-Identifier=02-00-00-00-00-01:vap4, Acct-Session-Id=ABCDEF1234567890, Acct-Multi-Session-Id=123456890ABCDEF, NAS-Port-Type=Wireless - IEEE 802.11, Connect-Info=CONNECT 54.00 Mbps / 802.11ax / RSSI: 22 / Channel: 36, undefined-186=00:01:02:04, undefined-187=00:01:02:04, undefined-188=00:01:02:01, NetworkDeviceProfileName=Cisco, NetworkDeviceProfileId=33333333-3333-3333-3333-333333333333, IsThirdPartyDeviceFlow=false, RadiusFlowType=Wireless802_1x, SSID=02-00-00-00-00-01:InterneTLS, AcsSessionID=example/111111111/222222, AuthenticationIdentityStore=AD_TEST, AuthenticationMethod=x509_PKI, SelectedAccessService=Default Network Access, SelectedAuthorizationProfiles=Cisco_VLAN_WiFi_INT_WW, IsMachineAuthentication=true, RequestLatency=61, IdentityGroup=Endpoint Identity Groups:Profiled, Step=11001, Step=11017, Step=11117, Step=15049, Step=15008, Step=15048, Step=11507, Step=12500, Step=11006, Step=11001, Step=11018, Step=12502, Step=61025, Step=12800, Step=12545, Step=12542, Step=12805, Step=12806, Step=12807, Step=12808, Step=12809, Step=12810, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=12810, Step=12571, Step=12571, Step=12811, Step=12812, Step=12813, Step=12803, Step=12804, Step=12801, Step=12802, Step=12816, Step=12509, Step=12505, Step=11006, Step=11001, Step=11018, Step=12504, Step=15041, Step=15048, Step=22072, Step=22071, Step=15013, Step=24433, Step=24325, Step=24313, Step=24319, Step=24323, Step=24700, Step=22037, Step=12506, Step=61026, Step=15036, Step=24209, Step=24211, Step=15048, Step=24433, Step=24355, Step=24435, Step=15048, Step=15048, Step=15048, Step=15016, Step=22081, Step=22080, Step=11503, Step=11002, SelectedAuthenticationIdentityStores=Preloaded_Certif_Profile_TEST, AuthenticationStatus=AuthenticationPassed, NetworkDeviceGroups=Location#All Locations#Nantes, NetworkDeviceGroups=Device Type#All Device Types#AP_EXAMPLE, NetworkDeviceGroups=IPSEC#Is IPSEC Device#No, IdentityPolicyMatchedRule=Dot1X, AuthorizationPolicyMatchedRule=USER_WIFI_INTERNE_TLS, EapAuthentication=EAP-TLS, cisco-av-pair=AuthenticationIdentityStore=AD_TEST, cisco-av-pair=FQSubjectName=44444444-4444-4444-4444-444444444444#lap-12345$@example.local, cisco-av-pair=UniqueSubjectID=11111111111111111111aaaaaaaaaaaaaaaaaaaa, Serial Number=00 01 02 03 04 05 06 07 08 09 0A 0B 0C 0D 0E 0E 10 11 12, Subject - Common Name=JOHNDOE.example.com, Subject Alternative Name=JOHNDOE.example.com, CPMSessionID=abc12345, EndPointMACAddress=02-00-00-00-00-02, PostureAssessmentStatus=NotApplicable, EndPointMatchedProfile=Intel-Device, ISEPolicySetName=REDACTED, IdentitySelectionMatchedRule=Dot1X, StepLatency=1=0;2=0;3=0;4=1;5=0;6=1;7=0;8=0;9=30;10=0;11=1;12=0;13=0;14=0;15=0;16=1;17=0;18=0;19=25;20=0;21=0;22=0;23=0;24=37;25=0;26=0;27=0;28=0;29=15;30=0;31=0;32=0;33=0;34=15;35=0;36=0;37=0;38=0;39=16;40=0;41=1;42=0;43=0;44=15;45=0;46=0;47=0;48=0;49=170;50=0;51=0;52=0;53=0;54=16;55=0;56=0;57=0;58=0;59=15;60=0;61=1;62=0;63=0;64=0;65=1;66=2;67=0;68=0;69=0;70=0;71=0;72=0;73=0;74=0;75=1;76=33;77=0;78=1;79=0;80=0;81=1;82=0;83=0;84=0;85=4;86=0;87=0;88=0;89=1;90=0;91=0;92=0;93=0;94=1;95=3;96=4;100=3;101=0;102=0;103=1;104=0;105=0;106=0;107=1, MFCInfoHardwareManufacturer=Intel Corporation, MFCInfoHardwareModel=Intel-Device, MFCInfoEndpointType=Workstation , AD-Host-Resolved-Identities=JOHNDOE$@example.local, AD-Host-Candidate-Identities=JOHNDOE$@example.local, AD-Host-Join-Point=TEST.LOCAL, StepData=5= DEVICE.Location, StepData=63=certificate for JOHNDOE.example.com, StepData=64=certificate for REDACTED, StepData=80= Normalised Radius.RadiusFlowType, StepData=81=All_User_ID_Stores, StepData=83=AD_TEST, StepData=84=AD_TEST, StepData=85=CN=JOHNDOE.example.com, JOHNDOE.example.com, JOHNDOE.example.com, StepData=86=example.local, StepData=87=example.local, StepData=89=AD_TEST, StepData=96= EndPoints.EndPointPolicy, StepData=0=AD_TEST, StepData=1=example.local, StepData=2=AD_TEST, StepData=100= AD_TEST.ExternalGroups, StepData=101= DEVICE.Device Type, StepData=102= Radius.Called-Station-ID, TotalAuthenLatency=417, ClientLatency=356, AD-Host-Resolved-DNs=CN=JOHNDOE,OU=HYBRID,OU=ORDINATEURS,DC=TEST,DC=local, AD-Host-DNS-Domain=example.local, AD-Groups-Names=example.local/SYSTEME/EXAMPLE/TEST, AD-Host-NetBios-Name=TEST, IsMachineIdentity=true, AD-Host-SamAccount-Name=JOHNDOE$, AD-Host-Qualified-Name=JOHNDOE$@example.local, allowEasyWiredSession=false, TLSCipher=ECDHE-RSA-AES256-GCM-SHA384, TLSVersion=TLSv1.2, DTLSSupport=Unknown, Subject=CN=JOHNDOE.example.com, Subject Alternative Name - DNS=JOHNDOE.example.com, Issuer=CN=REDACTED,DC=TEST,DC=local, Issuer - Common Name=REDACTED, Issuer - Domain Component=TEST, Issuer - Domain Component=local, Key Usage=0, Key Usage=2, Extended Key Usage - Name=138, Extended Key Usage - Name=132, Extended Key Usage - Name=130, Extended Key Usage - OID=1.3.6.1.4.1.311.10.3.4, Extended Key Usage - OID=1.3.6.1.5.5.7.3.4, Extended Key Usage - OID=1.3.6.1.5.5.7.3.2, Template Name=1.3.6.1.4.1.311.21.8.12772041.905510.6439332.852183.9969916.94.7965419.54627, Days to Expiry=255, Issuer - Fingerprint SHA-256=01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b, AKI=00:11:22:33:44:55:66:77:88:99:AA:BB:CC:DD:EE:FF:01:02:03:04, HostIdentityGroup=Endpoint Identity Groups:Profiled, ExternalGroups=S-1-2-3, Network Device Profile=Cisco, Location=Location#All Locations#Nantes, Device Type=Device Type#All Device Types#AP_EXAMPLE, IPSEC=IPSEC#Is IPSEC Device#No, EndPointPolicy=55555555-5555-5555-5555-555555555555, Name=Endpoint Identity Groups:Profiled, Response={User-Name=JOHNDOE$@example.local; Class=CACS:abc12345:example/111111111/222222; Tunnel-Type=(tag=1) VLAN; Tunnel-Medium-Type=(tag=1) 802; Tunnel-Private-Group-ID=(tag=1) 157; MS-MPPE-Send-Key=****; MS-MPPE-Recv-Key=****; LicenseTypes=1; },
```
{% endtab %}
{% tab title="test_boot_request" %}
```
0000005921 7 5  02-22-33-44-55-66:EVENT_REASON\,dhcp-parameter-request-list=1\, 3\, 6\, 15\, 31\, 33\, 43\, 44\, 46\, 47\, 119\, 121\, 249\, 252\,OperatingSystem=Windows\,PostureApplicable=Yes\,User-Fetch-Department=\,AD-Last-Fetch-Time=1759879885138\,Issuer=CN=COMPANY-SUB-CA\\OU=DSI\\O=COMPANY\\L=RENNES\\C=FR\,NmapSubnetScanID=0\,AD-Host-DNS-Domain=domain.example.com\,Device Identifier=\,Airespace-Wlan-Id=12\,ipv6=\,Issuer - Organization=COMPANY\,TotalAuthenLatency=2\,MatchedPolicyID=11111111-1111-1111-1111-111111111111\,Service-Type=Framed\,op=BOOTREQUEST\,UserName=j.doe@domain.example.com\,FeedService=false\,TLSVersion=TLSv1.2\,AD-Host-NetBios-Name=DOMAIN\,Issuer - Location=RENNES\,SelectedAuthorizationProfiles=PermitAccess\,host-name=example.com\,COMPANY_LAN=COMPANY_LAN#COMPANY_LAN\,Subject=CN=example.com.DOMAIN.example.com\,
```
{% endtab %}
{% tab title="test_cmd_authorization" %}
```
0085509171 4 0 2026-01-07 19:51:20.282 +00:00 5510785544 5202 NOTICE Device-Administration: Command Authorization succeeded, ConfigVersionId=242, Device IP Address=1.1.1.1, DestinationIPAddress=2.2.2.2, DestinationPort=49, UserName=Username1, CmdSet=[ CmdAV=show CmdArgAV=ipv6 CmdArgAV=mld CmdArgAV=snooping CmdArgAV=<cr> ], Protocol=Tacacs, MatchedCommandSet=AllowAllCommands, NetworkDeviceName=example.local, Type=Authorization, Privilege-Level=1, Authen-Type=ASCII, Service=None, User=Username1, Port=tty1, Remote-Address=3.3.3.3, Authen-Method=None, Service-Argument=shell, NetworkDeviceProfileId=11111111-1111-1111-1111-111111111111, AcsSessionID=EXAMPLE/11111/22222, AuthenticationIdentityStore=IT_AD, AuthenticationMethod=Lookup, SelectedAccessService=Default Device Admin, SelectedCommandSet=AllowAllCommands, IsMachineAuthentication=false, RequestLatency=90, Step=13005, Step=15049, Step=15008, Step=15048, Step=15041,
```
{% endtab %}
{% tab title="test_conf_events" %}
```
INFO: Configuration Changed: Admin=john.doe; Object Type=EPPurgeScheduler; Object Name=f36afcff-e3af-4a70-99c0-5e5304c1c336
```
{% endtab %}
{% tab title="test_failed_attempts" %}
```
Oct 27 14:29:31 HOST-01 CISE_Failed_Attempts 0001027727 1 0 2025-10-27 14:29:31.301 +01:00 0015075255 5400 NOTICE Failed-Attempt: Authentication failed, ConfigVersionId=11, Device IP Address=1.2.3.4, Device Port=42568, DestinationIPAddress=1.2.3.4, DestinationPort=1812, RadiusPacketType=AccessRequest, UserName=user1, Protocol=Radius, NetworkDeviceName=DEVICE-01, User-Name=aabbccddeeff, NAS-IP-Address=1.2.3.4, NAS-Port=19, Service-Type=Call Check, Called-Station-ID=user1:, Calling-Station-ID=user1, NAS-Port-Type=Ethernet, cisco-av-pair=audit-session-id=000000000000000000000000, OriginalUserName=aabbccddeeff, NetworkDeviceProfileName=Cisco, NetworkDeviceProfileId=00000000-0000-0000-0000-000000000000, IsThirdPartyDeviceFlow=false, RadiusFlowType=WiredMAB, SSID=user1:, AcsSessionID=HOST-01/000000000/000000, AuthenticationIdentityStore=Internal Endpoints, AuthenticationMethod=Lookup, SelectedAccessService=Default Network Access, SelectedAuthorizationProfiles=DenyAccess, UseCase=Host Lookup, RequestLatency=25, IdentityGroup=Endpoint Identity Groups:Profiled, FailureReason=15039 Rejected per authorization profile, Step=11001, Step=11017, Step=11027, Step=15049, Step=15008, Step=15048, Step=15041, Step=15048, Step=15013, Step=24209, Step=24211, Step=22037, Step=15036, Step=15048, Step=15048, Step=15048, Step=24432, Step=24325, Step=24313, Step=24318, Step=24322, Step=24352, Step=24412, Step=15048, Step=15048, Step=15016, Step=15039, Step=11003, SelectedAuthenticationIdentityStores=Internal Endpoints, NetworkDeviceGroups=Location#All Locations#SITE-01, NetworkDeviceGroups=Device Type#All Device Types#SW_Vendor_Site, NetworkDeviceGroups=IPSEC#Is IPSEC Device#No, IdentityPolicyMatchedRule=MAB, AuthorizationPolicyMatchedRule=Default, cisco-av-pair=AuthenticationIdentityStore=Internal Endpoints, UserType=Host, CPMSessionID=000000000000000000000000, EndPointMACAddress=user1, EndPointMatchedProfile=VENDOR-Device, DeviceRegistrationStatus=notRegistered, ISEPolicySetName=POLICY-01, IdentitySelectionMatchedRule=MAB, StepLatency=1=0;2=1;3=0;4=0;5=0;6=1;7=0;8=1;9=0;10=1;11=0;12=0;13=12;14=5;15=0;23=3;24=0;25=1;26=0;27=0, StepData=5= DEVICE.Location, StepData=7= Normalised Radius.RadiusFlowType, StepData=8=Internal Endpoints, StepData=13= EndPoints.LogicalProfile, StepData=14= EndPoints.EndPointPolicy, StepData=15= DEVICE.Device Type, StepData=0=AD_EXAMPLE, StepData=1=user1, StepData=2=example.local, StepData=3=example.local, StepData=5=ERROR_NO_SUCH_USER, StepData=6=AD_EXAMPLE, StepData=23= AD_EXAMPLE.ExternalGroups, StepData=24= Radius.Called-Station-ID, TotalAuthenLatency=25, ClientLatency=0, DTLSSupport=Unknown, HostIdentityGroup=Endpoint Identity Groups:Profiled, Network Device Profile=Cisco, Location=Location#All Locations#SITE-01, Device Type=Device Type#All Device Types#SW_Vendor_Site, IPSEC=IPSEC#Is IPSEC Device#No, EndPointPolicy=00000000-0000-0000-0000-000000000000, Name=Endpoint Identity Groups:Profiled, Response={RadiusPacketType=AccessReject; AuthenticationResult=Passed; UserName=AA:BB:CC:DD:EE:FF; },
```
{% endtab %}
{% tab title="test_failed_attempts_2" %}
```
CISE_Failed_Attempts 0000815086 4 1 SSID=11-22-33-44-55-66, AcsSessionID=HOST_01/552714706/823738, AuthenticationIdentityStore=Internal Endpoints, AuthenticationMethod=Lookup, SelectedAccessService=Selected_Service, SelectedAuthorizationProfiles=DenyAccess, UseCase=Host Lookup, RequestLatency=12, IdentityGroup=Endpoint Identity Groups:Profiled, FailureReason=15039 Rejected per authorization profile, Step=11001, Step=11017, Step=11027, Step=15049, Step=15008, Step=15048, Step=15048, Step=15048, Step=15048, Step=15041, Step=15048, Step=15013, Step=24209, Step=24211, Step=22037, Step=15036, Step=15048, Step=15048, Step=24032, Step=24017, Step=24019, Step=24034, Step=24031, Step=24017, Step=24019, Step=15048, Step=24032, Step=24017, Step=24019, Step=24034, Step=24031, Step=24017, Step=24019, Step=15048, Step=15048, Step=15016, Step=15039, Step=11003, SelectedAuthenticationIdentityStores=Internal Endpoints, NetworkDeviceGroups=Location#All Locations#EU#France#RENNES,#15
```
{% endtab %}
{% tab title="test_failed_attempts_3" %}
```
CISE_Failed_Attempts 0000815085 5 4 IPSEC=IPSEC#Is IPSEC Device#No, Name=Endpoint Identity Groups:Profiled, Response={RadiusPacketType=AccessReject; AuthenticationResult=Passed; UserName=12:22:33:44:55:66; },#15
```
{% endtab %}
{% tab title="test_kv_with_colon_1" %}
```
0000087238 3 1  AcsSessionID=ISE-CISCO/1111111/222222, AuthenticationIdentityStore=Internal Endpoints, AuthenticationMethod=Lookup, SelectedAccessService=AuthenticationMAB, SelectedAuthorizationProfiles=DenyAccess, UseCase=Host Lookup, RequestLatency=5, IdentityGroup=Endpoint Identity Groups:Unknown, FailureReason=15039 Rejected per authorization profile, Step=11001, Step=11017, Step=11027, Step=15049, Step=15008, Step=15048, Step=15048, Step=15048, Step=15041, Step=15013, Step=24209, Step=24211, Step=22037, Step=15036, Step=15016, Step=15039, Step=11003, SelectedAuthenticationIdentityStores=Internal Endpoints, NetworkDeviceGroups=Device Type#All Device Types#Switch, NetworkDeviceGroups=IPSEC#Is IPSEC Device#No, NetworkDeviceGroups=Location#All Locations, IdentityPolicyMatchedRule=Authentication Rule 1, AuthorizationPolicyMatchedRule=Default, cisco-av-pair=AuthenticationIdentityStore=Internal Endpoints, UserType=Host, CPMSessionID=ABCDEF0123456,
```
{% endtab %}
{% tab title="test_kv_with_colon_2" %}
```
0000089788 3 2  EndPointMACAddress=02-11-22-33-44-55, EndPointMatchedProfile=Unknown, DeviceRegistrationStatus=notRegistered, ISEPolicySetName=MAB, IdentitySelectionMatchedRule=Authentication Rule 1, StepLatency=1=0\;2=0\;3=0\;4=0\;5=0\;6=1\;7=0\;8=0\;9=1\;10=0\;11=1\;12=0\;13=0\;14=1\;15=0\;16=0, StepData=5= DEVICE.Device Type, StepData=6= Radius.NAS-IP-Address, StepData=7= Normalised Radius.RadiusFlowType, StepData=9=Internal Endpoints, TotalAuthenLatency=4, ClientLatency=0, DTLSSupport=Unknown, HostIdentityGroup=Endpoint Identity Groups:Unknown, Network Device Profile=Cisco, Location=Location#All Locations, Device Type=Device Type#All Device Types#Switch, IPSEC=IPSEC#Is IPSEC Device#No, Name=Endpoint Identity Groups:Unknown, Response={RadiusPacketType=AccessReject; AuthenticationResult=Passed; UserName=02:00:00:00:00:00; },
```
{% endtab %}
{% tab title="test_mab_username_is_mac" %}
```
CISE_Passed_Authentications 0000815090 6 5 NetworkDeviceName=switch01, UserName=02:1a:2b:3c:4d:5e, SelectedAuthenticationIdentityStores=Internal Endpoints,#15
```
{% endtab %}
{% tab title="test_mab_username_is_mac_auth_status" %}
```
CISE_Passed_Authentications 0000815091 6 5 UserName=aa:bb:cc:dd:ee:ff, AuthenticationStatus=AuthenticationPassed, NetworkDeviceName=switch02,#15
```
{% endtab %}
{% tab title="test_manage_user_host_names_passed_authentication" %}
```
0002108212 9 0 2026-08-11 14:15:26.242 +02:00 0079500372 5200 NOTICE Passed-Authentication: Authentication succeeded, ConfigVersionId=16, Device IP Address=198.51.100.2, DestinationIPAddress=198.51.100.83, DestinationPort=1812, UserName=User1, Protocol=Radius, NetworkDeviceName=SWITCH-GROUP-01, User-Name=host/User1, NAS-Port=585, State=64CPMSessionID=000000000000000000000000\;36SessionID=HOST-01/000000000/000000\;, Called-Station-ID=02-00-00-00-00-11, Calling-Station-ID=02-00-00-00-00-13, NAS-Identifier=SW01-EDGE, Acct-Session-Id=0000000000000000, NAS-Port-Type=Ethernet, Tunnel-Private-Group-ID=(tag=0) 1, NAS-Port-Id=ge-0/0/31.0, EAP-Key-Name=00:, NetworkDeviceProfileName=Cisco, NetworkDeviceProfileId=00000000-0000-0000-0000-000000000000, IsThirdPartyDeviceFlow=false, SSID=40-9e-a4-0c-bd-80, AcsSessionID=HOST-01/000000000/000000, AuthenticationMethod=x509_PKI,
```
{% endtab %}
{% tab title="test_manage_user_host_names_radius_accounting" %}
```
0002108191 2 0 2026-08-11 14:14:31.415 +02:00 0079499344 3000 NOTICE Radius-Accounting: RADIUS Accounting start request, ConfigVersionId=16, Device IP Address=198.51.100.2, UserName=User1, NetworkDeviceName=SWITCH-GROUP-01, User-Name=User1, NAS-Port=603, Service-Type=Call Check, Framed-MTU=1514, Class=CACS:000000000000000000000000:HOST-01/000000000/000000, Session-Timeout=3600, Called-Station-ID=02-00-00-00-00-11, Calling-Station-ID=02-00-00-00-00-02, NAS-Identifier=SW01-EDGE, Acct-Status-Type=Start, Acct-Session-Id=0000000000000000, Acct-Authentic=RADIUS, Event-Timestamp=1786450471, Tunnel-Private-Group-ID=(tag=0) 1, NAS-Port-Id=ge-0/0/5.0, QuickResponseSent=false, AcsSessionID=HOST-01/000000000/000000, SelectedAccessService=Default Network Access, UseCase=Host Lookup, RequestLatency=1, Step=11004, Step=11017, Step=11027, Step=15049, Step=15008, Step=15048, Step=22095, Step=11005,
```
{% endtab %}
{% tab title="test_miscellaneous" %}
```
INFO: 5 endpoint(s) purged successfully
```
{% endtab %}
{% tab title="test_miscellaneous1" %}
```
2023-06-07 04:26:17.306 +0200 60198 INFO null: MnT purge event occurred, MESSAGE=completed successfully,
```
{% endtab %}
{% tab title="test_miscellaneous2" %}
```
WARN: AcsSyslogContentAaaDiagnostics:: ACTIVE_DIRECTORY_DIAGNOSTIC_TOOL_ISSUES_FOUND need to complete
```
{% endtab %}
{% tab title="test_network_info_events" %}
```
INFO: EAP Connection Timeout : Server=example.com; NAS IP Address=1.2.3.4; NAS Identifier=02:00:00:00:00:00:test1
```
{% endtab %}
{% tab title="test_network_info_events1" %}
```
0000738292 7 0 2025-01-09 09:28:49.914 +01:00 0043796555 5200 NOTICE Passed-Authentication: Authentication succeeded, ConfigVersionId=186, Device IP Address=192.0.2.1, DestinationIPAddress=1.2.3.4, DestinationPort=1812, UserName=user1, Protocol=Radius, NetworkDeviceName=MGCUH1-3, User-Name=user1, NAS-IP-Address=192.0.2.1, NAS-Port=1001, Service-Type=Framed, Framed-MTU=1449, State=37CPMSessionID=XXXXXXXXXXXXXX\;36SessionID=MGDFSISE2/515448264/543038\;, Called-Station-ID=02:22:33:44:55:66, Calling-Station-ID=02:22:33:44:66:77, NAS-Identifier=MGCUH1-3, NAS-Port-Type=Wireless - IEEE 802.11, NAS-Port-Id=Capwap2, EAP-Key-Name=, cisco-av-pair=service-type=Framed, cisco-av-pair=audit-session-id=XXXXXXXXXXXXXX, cisco-av-pair=method=dot1x, cisco-av-pair=cisco-wlan-ssid=DFS, Airespace-Wlan-Id=5, NetworkDeviceProfileName=Cisco, NetworkDeviceProfileId=aaaaaaaaaaaaaaaaaaaaa,#015
```
{% endtab %}
{% tab title="test_network_info_events2" %}
```
CISE_RADIUS_Accounting 0002391460 1 0 2025-07-30 11:50:34.267 +02:00 0023023046 3002 NOTICE Radius-Accounting: RADIUS Accounting watchdog update, ConfigVersionId=83, Device IP Address=1.2.3.4, UserName=user1, NetworkDeviceName=Test-Network-Device-Name, User-Name=user1, NAS-IP-Address=1.2.3.4, NAS-Port=50107, Framed-IP-Address=3.4.5.6, Class=CACS:0A0D00F90000001402268B53:ise/523393559/11169221, Called-Station-ID=02-00-00-00-00-00, Calling-Station-ID=user1, Acct-Status-Type=Interim-Update, Acct-Delay-Time=0, Acct-Input-Octets=1848852125, Acct-Output-Octets=2808400785, Acct-Session-Id=00000070, Acct-Input-Packets=27991836, Acct-Output-Packets=40488347, Event-Timestamp=1753869011, NAS-Port-Type=Ethernet, NAS-Port-Id=GigabitEthernet0/7, cisco-av-pair=audit-session-id=0A0D00F90000001402268B53, cisco-av-pair=vlan-id=1330, cisco-av-pair=method=mab, AcsSessionID=MGMT-ISE01/0000000000/2185126, SelectedAccessService=Default Network Access, RequestLatency=3, Step=11004, Step=11017, Step=15049, Step=15008, Step=15048, Step=15048, Step=22094, Step=11005, NetworkDeviceGroups=Location#All Locations#Test Test#LAN#ACA, NetworkDeviceGroups=Device Type#All Device Types#Switch#2960L, NetworkDeviceGroups=IPSEC#Is IPSEC Device#No, CPMSessionID=0A0D00F90000001402268B53, StepLatency=1=0\;2=0\;3=0\;4=1\;5=0\;6=1\;7=0, StepData=4= Normalised Radius.TTTTT, StepData=5= Normalised Radius.RadiusFlowType, TotalAuthenLatency=3, ClientLatency=0, Model Name=Unknown, Software Version=Unknown, Network Device Profile=Cisco, Location=Location#All Locations#Test Test#LAN#ACA, Device Type=Device Type#All Device Types#Switch#2960L, IPSEC=IPSEC#Is IPSEC Device#No,
```
{% endtab %}
{% tab title="test_network_info_events3" %}
```
0000000000 1 0 2025-07-29 14:07:18.047 +02:00 0000000000 51000 NOTICE Administrator-Login: Administrator authentication failed, ConfigVersionId=XX, AdminInterface=GUI, AdminIPAddress=1.2.3.4, AdminName=user1, OperationMessageText=Authentication failed due to invalid user or password, or account is disabled/locked,
```
{% endtab %}
{% tab title="test_network_info_events4" %}
```
CISE_Administrative_and_Operational_Audit 0000000000 1 0 2025-07-29 14:07:18.047 +02:00 0000000000 51000 NOTICE Administrator-Login: Administrator authentication failed, ConfigVersionId=XX, AdminInterface=GUI, AdminIPAddress=1.2.3.4, AdminName=user1, OperationMessageText=Authentication failed due to invalid user or password, or account is disabled/locked,
```
{% endtab %}
{% tab title="test_network_info_events5" %}
```
0017407182 7 4  WiFi iPhone-ABC1234.example.com Example Cert\, iPhone-ABC1234.example.com \, 11111111-1111-1111-1111-111111111111, StepData=34=a1.example.org, StepData=35=a1.example.org, StepData=36=b1.example.org\,Domain trust is one-way, StepData=37=example.net\,Domain trust is one-way, StepData=38=EXAMPLE.LOCAL\,Domain trust is one-way, StepData=40=ERROR_NO_SUCH_USER, StepData=41=IT_AD, StepData=51= Network Access.NetworkDeviceName, StepData=52= CERTIFICATE.Issuer - Common Name, TotalAuthenLatency=27, ClientLatency=15, IsMachineIdentity=false, allowEasyWiredSession=false, TLSCipher=ECDHE-RSA-AES256-GCM-SHA384, TLSVersion=TLSv1.2, DTLSSupport=Unknown, Subject=CN=WiFi iPhone-ABC1234.example.com Example Cert, Subject Alternative Name - Other Name=iPhone-ABC1234.example.com , Subject Alternative Name - DNS=11111111-1111-1111-1111-111111111111, Issuer=CN=Example Sub CA G2\,DC=a1\,DC=example.org, Issuer - Common Name=Example Sub CA G2, Issuer - Domain Component=a1, Issuer - Domain Component=example.org,
```
{% endtab %}
{% tab title="test_network_info_events6" %}
```
0003023466 4 3  DTLSSupport=Unknown, HostIdentityGroup=Endpoint Identity Groups:Unknown, Model Name=9800-CL, Network Device Profile=Cisco, Location=Location#All Locations#SWE#Azure, Device Type=Device Type#All Device Types#WLC9800, IPSEC=IPSEC#Is IPSEC Device#No, Name=Endpoint Identity Groups:Unknown, Response={UserName=02:00:00:00:00:01; User-Name=02-00-00-00-00-01; Class=CACS:01BCDEF023:ABC/111111/22222; cisco-av-pair=url-redirect-acl=GS-Redirect_ACL; cisco-av-pair=url-redirect=https://example.com; cisco-av-pair=profile-name=Unknown; LicenseTypes=1; },
```
{% endtab %}
{% tab title="test_network_info_events7" %}
```
0017407213 1 0 2026-01-22 17:20:22.444 +01:00 1165981159 61025 NOTICE Administrative and Operational Audit: Open secure connection with TLS peer, ConfigVersionId=167, UserName=USERNAME, ISELocalAddress=1.1.1.1:1812, ISEModuleName=EAP_SERVER, ISEServiceName=EAP-TLS Server, PeerAddress=02-00-00-00-00-01, PeerName=iPhone-ABC123.example.com , ConnectionStatus=Succeeded, UniqueConnectionIdentifier =11111111-1111-1111-1111-111111111111,
```
{% endtab %}
{% tab title="test_network_info_events8" %}
```
0003023463 3 0 2026-01-22 17:20:15.900 +00:00 0196666985 3000 NOTICE Radius-Accounting: RADIUS Accounting start request, ConfigVersionId=226, Device IP Address=2.2.2.2, UserName=02-00-00-00-00-01, NetworkDeviceName=DEVICE_NAME, User-Name=02-00-00-00-00-01, NAS-IP-Address=2.2.2.2, NAS-Port=20012, Framed-IP-Address=1.1.1.1, Class=CACS:01234ABC:ABC/111111/222222, Called-Station-ID=02-00-00-00-00-02, Called-Station-ID=example:abcs, Calling-Station-ID=02-00-00-00-00-01, NAS-Identifier=DEVICE_NAME, Acct-Status-Type=Start, Acct-Delay-Time=0, Acct-Session-Id=00000123, Acct-Authentic=Remote, Event-Timestamp=1769102415, NAS-Port-Type=Wireless - IEEE 802.11, NAS-Port-Id=example, cisco-av-pair=dc-profile-name=Un-Classified Device, cisco-av-pair=dc-device-name=Unknown Device, cisco-av-pair=dc-device-class-tag=Un-Classified Device, cisco-av-pair=dc-certainty-metric=0,
```
{% endtab %}
{% tab title="test_network_response" %}
```
0001514749 7 6  Response={Class=CACS:XXXXXXXXX:asdsa/000000/111111; Tunnel-Type=(tag=1) VLAN; Tunnel-Medium-Type=(tag=1) 802; Tunnel-Private-Group-ID=(tag=1) COMPUTER; EAP-Key-Name=EAP-Key-VALUE; MS-MPPE-Send-Key=****; MS-MPPE-Recv-Key=****; LicenseTypes=1; },#015
```
{% endtab %}
{% tab title="test_network_warm1" %}
```
WARN: Dynamic Authorization Failed for Device : Server=example.com; Calling Station Id=N/A; Network device IP=1.2.3.4; Network Device
```
{% endtab %}
{% tab title="test_network_warm2" %}
```
WARN: Profiler SNMP Request Failure : Server= example.com; NAD Address=1.2.3.4; Error Message=Request timed out.
```
{% endtab %}
{% tab title="test_network_warn_events" %}
```
WARN: TrustSec deploy verification failed to reach NAD.: Device Name=device005.internal.example.org; Device Ip=1.2.3.4; Device login username=admin
```
{% endtab %}
{% tab title="test_passed_authentication" %}
```
CISE_Passed_Authentications 0000815089 10 8 DC=infra,DC=xxxxx, Issuer - Common Name=XXX Devices CA, Issuer - Domain Component=xxx, Issuer - Domain Component=infra, Issuer - Domain Component=xxxxx, Key Usage=0, Key Usage=2, Extended Key Usage - Name=130, Extended Key Usage - OID=1.1.1.1.1.1.1.1.1, Template Name=2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2, Days to Expiry=261, Issuer - Fingerprint SHA-256=a0946a7af563dbc3397893f7313410cb9087fcab14566096e7f1b44992251e62, AKI=33:33:33:33:33:33:33:33:33:33:33:33:33:33:33:33:33:33:33:33, HostIdentityGroup=Endpoint Identity Groups:Unknown, Model Name=9200, Network Device Profile=Cisco, Location=Location#All Locations#EU#France#RENNES, Device Type=Device Type#All Device Types#Wired#Switch#Cisco, IPSEC=IPSEC#Is IPSEC Device#No, distinguishedName=CN=TEST-NAME-01,OU=Laptops,OU=Computers,OU=RUM,DC=xxx,DC=infra,DC=xxxxx, ExternalGroups=S-1-2-3-4-5-6-7,#15
```
{% endtab %}
{% tab title="test_profiler_1" %}
```
0003361015 2 0 2025-05-07 14:29:08.974 +02:00 0051006044 80002 INFO  Profiler: Profiler EndPoint profiling event occurred, ConfigVersionId=183, OperatingSystem=Windows 11 Entreprise, EndpointCertainityMetric=50, EndpointIPAddress=1.2.3.4, EndpointMacAddress=AA:BB:CC:DD:EE:FF, EndpointMatchedPolicy=Windows11-Workstation, EndpointOUI=Intel Corporate, EndpointPolicy=Windows11-Workstation, EndpointProperty=chaddr=AA:BB:CC:DD:EE:FF,dhcp-class-identifier=MSFT 5.0,PolicyVersion=24,dhcp-message-type=DHCPREQUEST,EndPointPolicyID=57f40927-3b0a-46b8-9f03-78d47e1383c4,LogicalProfile=,client-fqdn=abcdef.example.local,EndPointVersion=340,FirstCollection=1744718839328,CacheUpdateTime=1746620948973,StaticAssignment=false,NmapScanCount=0,PostureExpiry=,hlen=6,AD-Operating-System=Windows 11 Entreprise,AD-Join-Point=EXAMPLE.LOCAL,PortalUser=,ciaddr=0.0.0.0,BYODRegistration=Unknown,dhcp-requested-address=1.2.3.4,Total Certainty Factor=50,MDMServerID=,
```
{% endtab %}
{% tab title="test_radius_accounting" %}
```
Oct 27 15:20:43 HOST-01 CISE_RADIUS_Accounting 0001042079 1 0 2025-10-27 15:20:43.919 +01:00 0015337799 3002 NOTICE Radius-Accounting: RADIUS Accounting watchdog update, ConfigVersionId=11, Device IP Address=1.2.3.4, UserName=user1, NetworkDeviceName=DEVICE-02, User-Name=user1, NAS-IP-Address=1.2.3.4, NAS-Port=42, Service-Type=Framed, Framed-IP-Address=1.2.3.4, Class=CACS:000000000000000000000000:HOST-01/000000000/000000, Called-Station-ID=user1:, Calling-Station-ID=user1, Acct-Status-Type=Interim-Update, Acct-Delay-Time=0, Acct-Input-Octets=921941396, Acct-Output-Octets=0, Acct-Session-Id=0000000000000000, Acct-Authentic=RADIUS, Acct-Session-Time=570009, Acct-Input-Packets=0, Acct-Output-Packets=35, Acct-Input-Gigawords=922518720, Acct-Output-Gigawords=28, Event-Timestamp=1761574843, NAS-Port-Type=Ethernet, cisco-av-pair=audit-session-id=000000000000000000000000, AcsSessionID=HOST-01/000000000/000000, SelectedAccessService=Default Network Access, RequestLatency=2, Step=11004, Step=11017, Step=15049, Step=15008, Step=22094, Step=11005, NetworkDeviceGroups=Location#All Locations#SITE-02, NetworkDeviceGroups=Device Type#All Device Types#SW_Vendor_Site, NetworkDeviceGroups=IPSEC#Is IPSEC Device#No, CPMSessionID=000000000000000000000000, StepLatency=1=0;2=0;3=1;4=0;5=0, TotalAuthenLatency=2, ClientLatency=0, Network Device Profile=Cisco, Location=Location#All Locations#SITE-02, Device Type=Device Type#All Device Types#SW_Vendor_Site, IPSEC=IPSEC#Is IPSEC Device#No,
```
{% endtab %}
{% tab title="test_radius_accounting_2" %}
```
CISE_RADIUS_Accounting 0000493168 3 2 NetworkDeviceGroups=IPSEC#Is IPSEC Device#No, NetworkDeviceGroups=Device Type#All Device Types, CPMSessionID=111111111111111111111111, TotalAuthenLatency=2, ClientLatency=0, Model Name=Unknown, Software Version=Unknown, Network Device Profile=Cisco, Location=Location#All Locations#DC1, Device Type=Device Type#All Device Types, IPSEC=IPSEC#Is IPSEC Device#No, #15
```
{% endtab %}
{% tab title="test_radius_accounting_3" %}
```
CISE_RADIUS_Accounting 0000493146 3 1 cisco-av-pair=dc-device-name=device_01, cisco-av-pair=dc-device-class-tag=Android-Device:Android, cisco-av-pair=dc-certainty-metric=30, cisco-av-pair=11:11:11:11:11:11:11:11:11:11:11:00:00:00:01:00:00:00:00:00:00:00, cisco-av-pair=dc-protocol-map=9, cisco-av-pair=http-tlv=User-Agent=Useragent/1.6.0 (Linux; U; Android 4.4.2; ALR-H450 Build/KOT49H), cisco-av-pair=dhcp-option=host-name=device_01, cisco-av-pair=dhcp-option=dhcp-class-identifier=dhcpcd-5.5.6, cisco-av-pair=dhcp-option=dhcp-parameter-request-list=1, 33, 3, 6, 15, 28, 51, 58, 59, cisco-av-pair=audit-session-id=6BF9680A001DC135219AFBFD, cisco-av-pair=vlan-id=2001, cisco-av-pair=method=mab, cisco-av-pair=cts:security-group-tag=0006, cisco-av-pair=cisco-wlan-ssid=C-Guest, cisco-av-pair=wlan-profile-name=C-Guest-CWA, Airespace-Wlan-Id=40, AcsSessionID=HOST_01/549140223/473883, SelectedAccessService=Default Network Access,#15
```
{% endtab %}
{% tab title="test_subject_data" %}
```
0000050179 9 4 Subject - Common Name=EXAMPLE, Subject Alternative Name=EXAMPLE.intra.example.net, Subject - Organization Unit=Std, Subject - Organization Unit=Abc, Subject - Organization Unit=Def, CPMSessionID=REDACTED, EndPointMACAddress=02-00-00-00-00-01, PostureAssessmentStatus=NotApplicable, EndPointMatchedProfile=Unknown, ISEPolicySetName=Policy 802.1X, IdentitySelectionMatchedRule=Default,
```
{% endtab %}
{% endtabs %}
