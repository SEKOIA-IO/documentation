
### Raw Events Samples { data-search-exclude }

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


=== "test_access_denied_001"

    ```
	%FTD-2-106001: Inbound TCP connection denied from 1.1.1.1/901 to 2.2.2.2/111 flags SYN  on interface LAN
    ```



=== "test_access_denied_002"

    ```
	%FTD-2-106006: Deny inbound UDP from 1.1.1.1/901 to 2.2.2.2/111 on interface LAN
    ```



=== "test_access_denied_003"

    ```
	%ASA-6-106012: Deny IP from 1.1.1.1 to 2.2.2.2, IP options: "Router Alert"
    ```



=== "test_access_denied_004"

    ```
	%ASA-6-106015: Deny TCP (no connection) from 2.2.2.2/52675 to 1.1.1.1/443 flags FIN ACK on interface ACME_interface
    ```



=== "test_access_denied_005"

    ```
	%ASA-1-106021: Deny ICMP reverse path check from 192.0.2.10 to 198.51.100.20 on interface outside
    ```



=== "test_access_denied_006"

    ```
	%ASA-4-106023: Deny udp src ACMEsL:1.1.1.1/320 dst identity:2.2.2.2/320 by access-group "ACME_group" [0x0, 0x0]
    ```



=== "test_access_denied_007"

    ```
	%ASA-6-106100: access-list ACME_INFRA permitted udp ACME_INFRA/1.1.1.1(42592) -> ACME/2.2.2.2(161) hit-cnt 1 first hit [0x42666c4c, 0x05739900]
    ```



=== "test_access_denied_008"

    ```
	%ASA-3-710003: TCP access denied by ACL from 192.0.2.10/35663 to public:198.51.100.20/80
    ```



=== "test_access_denied_009"

    ```
	%ASA-7-710005: TCP request discarded from 192.0.2.10/60732 to outside:198.51.100.20/443
    ```



=== "test_authentication_001"

    ```
	%FTD-5-109201: UAUTH: Session=0x00fee000, User=Username, Assigned IP=1.1.1.1, Succeeded adding entry.
    ```



=== "test_authentication_002"

    ```
	%ASA-6-113004: AAA user authentication Successful : server = 1.1.1.1 : user = admin
    ```



=== "test_authentication_003"

    ```
	%FTD-6-113004: AAA user authentication Successful : server =  1.1.1.1 : user = jdoe
    ```



=== "test_authentication_004"

    ```
	%FTD-6-113004: AAA user authorization Successful : server = 1.1.1.1 : user = Username
    ```



=== "test_authentication_005"

    ```
	Jun 07 2025 17:31:57: %ASA-6-113005: AAA user authentication Rejected : reason = Unspecified : server = 2.2.2.2 : user = ***** : user IP = 1.1.1.1
    ```



=== "test_authentication_006"

    ```
	%ASA-6-113012: AAA user authentication Successful : local database : user = admin
    ```



=== "test_authentication_007"

    ```
	%ASA-6-611101: User authentication succeeded: IP address: 1.1.1.1, Uname: admin
    ```



=== "test_authentication_008"

    ```
	%ASA-5-611103: User logged out: Uname: admin
    ```



=== "test_authentication_009"

    ```
	Jun 07 2025 16:16:20: %ASA-6-716039: Group <EXAMPLE> User <Username> IP <1.1.1.1> Authentication: rejected, Session Type: WebVPN.
    ```



=== "test_configuration_001"

    ```
	%ASA-5-111007: Begin configuration: 1.1.1.1 reading from http [POST]
    ```



=== "test_configuration_002"

    ```
	%ASA-5-111008: User 'admin' executed the 'login' command.
    ```



=== "test_configuration_003"

    ```
	%ASA-7-111009: User 'admin' executed cmd: show logging
    ```



=== "test_configuration_004"

    ```
	%ASA-5-111010 User 'admin', running 'CLI' from IP 1.1.1.1, executed 'ping 2.2.2.2'
    ```



=== "test_connection_001"

    ```
	%ASA-6-302013: Built inbound TCP connection 1800234408 for TTA-ACME-VDO_CAM:2.2.2.2/40454 (2.2.2.2/40454) to TTA-ACME-SRV_INFRA:1.1.1.1/53 (1.1.1.1/53)
    ```



=== "test_connection_002"

    ```
	%ASA-6-302013: Built inbound TCP connection 79601067 for internet:2.2.2.2/62197 (2.2.2.2/62197)(EXAMPLE\john.doe@example.org) to transit:1.1.1.1/88 (1.1.1.1/88)
    ```



=== "test_connection_003"

    ```
	%ASA-6-302013: Built inbound TCP connection 47267583 for outside:192.0.2.10/53100 (192.0.2.10/53100) to identity:198.51.100.20/443 (198.51.100.20/443) 0 1
    ```



=== "test_connection_004"

    ```
	%ASA-6-302014: Teardown TCP connection 3642851852 for outside:1.1.1.1/63677 to Pika:2.2.2.2/443 duration 0:10:06 bytes 4666 FIN Timeout from Pika
    ```



=== "test_connection_005"

    ```
	%ASA-6-302014: Teardown TCP connection 47267581 for outside:192.0.2.10/53086 to identity:198.51.100.20/443 duration 0:00:00 bytes 8980 TCP Reset-I from outside 0 2
    ```



=== "test_connection_006"

    ```
	%ASA-6-302015: Built inbound UDP connection 47267588 for outside:192.0.2.10/50285 (192.0.2.10/50285)(LOCAL\user1) to inside:198.51.100.20/53 (198.51.100.20/53) -1 -1 (user1)
    ```



=== "test_connection_007"

    ```
	%ASA-6-302016: Teardown UDP connection 28127374 for management:192.0.2.10/35523 to nlp_int_tap:198.51.100.20/4161 duration 0:02:02 bytes 101
    ```



=== "test_connection_008"

    ```
	%ASA-6-302016: Teardown UDP connection 47267552 for outside:192.0.2.10/50524(LOCAL\user1) to inside:198.51.100.20/53 duration 0:00:00 bytes 86 -1 -1 (user1)
    ```



=== "test_connection_009"

    ```
	%FTD-4-419002: Duplicate TCP SYN from INSIDE:192.0.2.10/49666 to INSIDE:198.51.100.20/443 with different initial sequence number
    ```



=== "test_connection_010"

    ```
	%ASA-7-609001: Built local-host inside:192.0.2.10
    ```



=== "test_connection_011"

    ```
	%ASA-7-609002: Teardown local-host outside:1.1.1.1 duration 0:10:26
    ```



=== "test_connection_012"

    ```
	%FTD-6-852001: Received Lightweight to full proxy event from application Snort for TCP flow 1.1.1.1/10000 to 2.2.2.2/47003
    ```



=== "test_icmp_001"

    ```
	%ASA-6-302020: Built inbound ICMP connection for faddr 1.1.1.1/10800 gaddr 2.2.2.2/0 laddr 2.2.2.2/0
    ```



=== "test_icmp_002"

    ```
	%ASA-6-302020: Built inbound ICMP connection for faddr 2.2.2.2/1(EXAMPLE\USERNAME) gaddr 1.1.1.1/0 laddr 1.1.1.1/0 (USER) type 8 code 0
    ```



=== "test_icmp_003"

    ```
	%ASA-6-302020: Built inbound ICMP connection for faddr 192.0.2.10/38596 gaddr 198.51.100.20/0 laddr 198.51.100.20/0 type 8 code 0 Internal-Data0/0:RX[9]
    ```



=== "test_icmp_004"

    ```
	%ASA-6-302020: Built inbound ICMP connection for faddr 3.3.3.3/14 gaddr 2.2.2.2/0 laddr 1.1.1.1/0 type 8 code 0
    ```



=== "test_icmp_005"

    ```
	%ASA-6-302021: Teardown ICMP connection for faddr 2.2.2.2/2189 gaddr 1.1.1.1/0 laddr 1.1.1.1/0 (admin)
    ```



=== "test_icmp_006"

    ```
	%ASA-6-302021: Teardown ICMP connection for faddr 3.3.3.3/14 gaddr 2.2.2.2/0 laddr 1.1.1.1/0 type 8 code 0
    ```



=== "test_icmp_007"

    ```
	%ASA-3-313001: Denied ICMP type=3, code=1 from 192.0.2.10 on interface public
    ```



=== "test_icmp_008"

    ```
	%ASA-4-313005: No matching connection for ICMP error message: icmp src outside:1.1.1.1(EXAMPLE\john.doe) dst inside:2.2.2.2 (type 3, code 3) on outside interface.  Original IP payload: udp src 2.2.2.2/53 dst 1.1.1.1/60717.
    ```



=== "test_icmp_009"

    ```
	%ASA-3-313008: Denied IPv6-ICMP type=136, code=0 from fe80::f037:5fbc:b824:230d on interface NEA-FOR-WIFOR
    ```



=== "test_ipsec_001"

    ```
	%ASA-4-750003: Local:2.2.2.2:500 Remote:HOSTNAME:500 Username:User1 IKEv2 Negotiation aborted due to ERROR: There was no IPSEC policy found for received TS
    ```



=== "test_ipsec_002"

    ```
	%FTD-4-750003 Local:2.2.2.2:500 Remote:1.1.1.1:500 Username:Username IKEv2 Negotiation aborted due to ERROR: Failed to authenticate the IKE SA
    ```



=== "test_ipsec_003"

    ```
	%FTD-4-750003: Local:2.2.2.2:500 Remote:1.1.1.1:500 Username:User1 IKEv2 Negotiation aborted due to ERROR: There was no IPSEC policy found for received TS
    ```



=== "test_ipsec_004"

    ```
	%ASA-5-750006: Local:192.0.2.10:500 Remote:HOSTNAME:500 Username:User1 IKEv2 SA UP. Reason: Parent SA Rekeyed
    ```



=== "test_ipsec_005"

    ```
	%FTD-5-750006: Local:2.2.2.2:4500 Remote:1.1.1.1:55543 Username:admin IKEv2 SA UP. Reason: New Connection Established
    ```



=== "test_nat_001"

    ```
	%ASA-6-305011: Built dynamic TCP translation from interco_pa_asa:2.2.2.2/35928 to dmz-gce:1.1.1.1/35928
    ```



=== "test_nat_002"

    ```
	%ASA-6-305012: Teardown dynamic TCP translation from interco_asa:2.2.2.2/55924 to dmz:1.1.1.1/55924 duration 0:00:15
    ```



=== "test_routing_001"

    ```
	%FTD-6-110002: Failed to locate egress interface for UDP from diagnostic:192.0.2.10/138 to 198.51.100.20/138
    ```



=== "test_routing_002"

    ```
	%ASA-6-110003: Routing failed to locate next hop for icmp from WAN:2.2.2.2/0 to WAN:1.1.1.1/0
    ```



=== "test_security_event_001"

    ```
	%NGIPS-1-430002: EventPriority: Low, DeviceUUID: 11111111-1111-1111-1111-111111111111, InstanceID: 2, FirstPacketSecond: 2021-04-30T11:31:19Z, ConnectionID: 4, AccessControlRuleAction: Allow, SrcIP: 2.2.2.2, DstIP: 1.1.1.1, ICMPType: Echo Request, ICMPCode: No Code, Protocol: icmp, IngressInterface: inside, EgressInterface: outside, ACPolicy: Default Allow All Traffic, AccessControlRuleName: test, Client: ICMP client, ApplicationProtocol: ICMP, InitiatorPackets: 1, ResponderPackets: 0, InitiatorBytes: 74, ResponderBytes: 0, NAPPolicy: Balanced Security and Connectivity
    ```



=== "test_security_event_002"

    ```
	%FTD-1-430002: EventPriority: Low, DeviceUUID: 11111111-1111-1111-1111-111111111111, InstanceID: 3, FirstPacketSecond: 2023-07-27T08:13:09Z, ConnectionID: 62230, AccessControlRuleAction: Allow, SrcIP: 2.2.2.2, DstIP: 1.1.1.1, SrcPort: 63853, DstPort: 443, Protocol: tcp, IngressInterface: WAN, EgressInterface: DMZ, IngressZone: OUT, EgressZone: DMZ, IngressVRF: Global, EgressVRF: Global, ACPolicy: ACPolicy, AccessControlRuleName: IN_KEMP_MAIL, Prefilter Policy: EXAMPLE L3-L4 Policy, InitiatorPackets: 2, ResponderPackets: 1, InitiatorBytes: 128, ResponderBytes: 66, NAPPolicy: Balanced Security and Connectivity
    ```



=== "test_security_event_003"

    ```
	%NGIPS-1-430003: EventPriority: Low, DeviceUUID: 11111111-1111-1111-1111-111111111111, InstanceID: 3, FirstPacketSecond: 2020-02-04T08:45:34Z, ConnectionID: 34774, AccessControlRuleAction: <br/>Block with reset, SrcIP: 1.1.1.1, DstIP: 2.2.2.2, SrcPort: 13723, DstPort: 80, Protocol: tcp, IngressInterface: outside, EgressInterface: seversDMZ, ACPolicy: Basic IPS/IDS and GeoIP block foreign contries, AccessControlRuleName: GeoBlock other Countries, Prefilter Policy: Unknown, ConnectionDuration: 0, InitiatorPackets: 1, ResponderPackets: 0, InitiatorBytes: 54, ResponderBytes: 0, NAPPolicy: Balanced Security and Connectivity
    ```



=== "test_security_event_004"

    ```
	%FTD-1-430003: EventPriority: Low, DeviceUUID: 11111111-1111-1111-1111-111111111111, InstanceID: 5, FirstPacketSecond: 2023-07-27T08:13:09Z, ConnectionID: 35868, AccessControlRuleAction: Allow, SrcIP: 3.3.3.3, DstIP: 1.1.1.1, SrcPort: 56901, DstPort: 53, Protocol: udp, IngressInterface: LAN, EgressInterface: WAN, IngressZone: LAN, EgressZone: OUT, IngressVRF: Global, EgressVRF: Global, ACPolicy: ACPolicy, AccessControlRuleName: SORTIE_SRVAD_DNS_OUT, Prefilter Policy: EXAMPLE L3-L4 Policy, User: User1, Client: DNS client, ApplicationProtocol: DNS, ConnectionDuration: 0, InitiatorPackets: 1, ResponderPackets: 1, InitiatorBytes: 88, ResponderBytes: 152, NAPPolicy: Balanced Security and Connectivity, DNSQuery: 1.fr.pool.ntp.example.org, DNSRecordType: a host address, DNSResponseType: No Error, DNS_TTL: 150, NAT_InitiatorPort: 22294, NAT_ResponderPort: 53, NAT_InitiatorIP: 4.4.4.4, NAT_ResponderIP: 2.2.2.2
    ```



=== "test_security_event_005"

    ```
	%FTD-1-430003: EventPriority: Low, DeviceUUID: 11111111-1111-1111-1111-111111111111, InstanceID: 5, FirstPacketSecond: 2023-07-27T08:13:09Z, ConnectionID: 35871, AccessControlRuleAction: Allow, SrcIP: 3.3.3.3, DstIP: 1.1.1.1, SrcPort: 50158, DstPort: 443, Protocol: tcp, IngressInterface: LAN, EgressInterface: WAN, IngressZone: LAN, EgressZone: OUT, IngressVRF: Global, EgressVRF: Global, ACPolicy: ACPolicy, AccessControlRuleName: SORTIE_INTERNET_ALL, Prefilter Policy: EXAMPLE L3-L4 Policy, User: User1, Client: SSL client, ApplicationProtocol: HTTPS, WebApplication: Trend Micro, ConnectionDuration: 0, InitiatorPackets: 10, ResponderPackets: 13, InitiatorBytes: 967, ResponderBytes: 5018, NAPPolicy: Balanced Security and Connectivity, SSLPolicy: None, SSLFlowStatus: Success, SSLCipherSuite: Unknown, SSLCertificate: 3ccc5ece59e81d905ed314c1e9af0f797393fec5, SSLVersion: Unknown, SSLServerCertStatus: Valid, SSLActualAction: Do Not Decrypt, SSLExpectedAction: Do Not Decrypt, SSLServerName: example.org, URLCategory: Computer Security, URLReputation: Trusted, URL: https://example.org, NAT_InitiatorPort: 36170, NAT_ResponderPort: 443, NAT_InitiatorIP: 4.4.4.4, NAT_ResponderIP: 2.2.2.2
    ```



=== "test_security_event_006"

    ```
	%FTD-1-430003: EventPriority: Low, DeviceUUID: deyyyyy-844d-11e7-b104-8d1450667052, InstanceID: 1, FirstPacketSecond: 2023-08-23T12:59:00Z, ConnectionID: 55087, AccessControlRuleAction: Allow, SrcIP: 3.3.3.3, DstIP: 1.1.1.1, SrcPort: 77777, DstPort: 80, Protocol: tcp, IngressInterface: LAN, EgressInterface: WAN, IngressZone: LAN, EgressZone: OUT, IngressVRF: Global, EgressVRF: Global, ACPolicy: ACPolicy, AccessControlRuleName: SORTIE_INTERNET_ALL, Prefilter Policy: LALALAND L3-L4 Policy, User: User1, UserAgent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.32 Safari/537.36, Client: Chrome, ClientVersion: 60.0.3112.32, ApplicationProtocol: HTTP, WebApplication: Google, ConnectionDuration: 0, InitiatorPackets: 5, ResponderPackets: 5, InitiatorBytes: 565, ResponderBytes: 484, NAPPolicy: Balanced Security and Connectivity, ReferencedHost: connectivitycheck.gstatic.example.com, URLCategory: Infrastructure and Content Delivery Networks, URLReputation: Favorable, URL: http://connectivitycheck.gstatic.example.com/generate_204, NAT_InitiatorPort: 77777, NAT_ResponderPort: 80, NAT_InitiatorIP: 2.2.2.2, NAT_ResponderIP: 1.1.1.1
    ```



=== "test_security_event_007"

    ```
	%FTD-1-430005: SrcIP: 2.2.2.2, DstIP: 1.1.1.1, SrcPort: 46004, DstPort: 80, Protocol: tcp, FileDirection: Download, FileAction: Malware Cloud Lookup, FileSHA256: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b, SHA_Disposition: Unavailable, SperoDisposition: Spero detection not performed on file, ThreatName: Win.Ransomware.Eicar::95.sbx.tg, FileName: eicar_com.zip, FileType: ZIP, FileSize: 184, ApplicationProtocol: HTTP, Client: cURL, User: User1, FirstPacketSecond: 2019-08-16T09:39:02Z, FilePolicy: malware-and-file-policy, FileStorageStatus: Not Stored (Disposition Was Pending), FileSandboxStatus: File Size Is Too Small, URI: http://www.example.org/download/eicar_com.zip
    ```



=== "test_ssl_001"

    ```
	%ASA-6-725001: Starting SSL handshake with client WAN:1.1.1.1/49238 for TLS session.
    ```



=== "test_ssl_002"

    ```
	%ASA-6-725002: Device completed SSL handshake with client WAN:1.1.1.1/65531
    ```



=== "test_ssl_003"

    ```
	%FTD-6-725002: Device completed SSL handshake with client INSIDE:192.0.2.10/59563 to 198.51.100.20/443 for TLSv1.3 session
    ```



=== "test_ssl_004"

    ```
	%ASA-6-725006: Device failed SSL handshake with client WAN:1.1.1.1/49699
    ```



=== "test_ssl_005"

    ```
	<166>Nov 09 2022 10:01:59: %ASA-6-725007: SSL session with client WAN:1.1.1.1/49486 terminated.
    ```



=== "test_ssl_006"

    ```
	%FTD-6-725007: SSL session with client INSIDE:192.0.2.10/49711 to 198.51.100.20/443 terminated
    ```



=== "test_system_001"

    ```
	%ASA-7-199019: Mar  6 21:58:53 Ipc[1234]: func return 1#012
    ```



=== "test_system_002"

    ```
	Task ran for 100 msec, Process = aaa_shim_thread, PC = abb111cc, Call stack =   0x000000aaab89d6a0  0x000000aaab88cdec  0x000000aaab88cd68
    ```



=== "test_threat_detection_001"

    ```
	%ASA-4-733100: [scanning] drop rate-1 exceeded. Current burst rate is 8 per second, max configured rate is 10; Current average rate is 23 per second, max configured rate is 5; Cumulative total count is 14188
    ```



=== "test_vpn_session_001"

    ```
	%FTD-4-113019: Group = EXAMPLE, Username = Username, IP = 1.1.1.1, Session disconnected. Session Type: IKEv2, Duration: 2h:28m:09s, Bytes xmt: 54735230, Bytes rcv: 27473152, Reason: Idle Timeout
    ```



=== "test_vpn_session_002"

    ```
	%FTD-6-113039: Group <EXAMPLE> User <Username> IP <1.1.1.1> AnyConnect parent session started.
    ```



=== "test_vpn_session_003"

    ```
	%ASA-6-716058: Group <EXAMPLE> User <Username> IP <1.1.1.1> AnyConnect session lost connection. Waiting to resume.
    ```



=== "test_vpn_session_004"

    ```
	%ASA-6-716059: Group <EXAMPLE> User <Username> IP <1.1.1.1> AnyConnect session resumed connection from IP <1.1.1.1>.
    ```



=== "test_vpn_session_005"

    ```
	%ASA-5-722011: Group <EXAMPLE> User <Username> IP <1.1.1.1> SVC Message: 17/WARNING: Reconnecting the VPN tunnel..
    ```



=== "test_vpn_session_006"

    ```
	%ASA-5-722012: Group <EXAMPLE> User <Username> IP <1.1.1.1> SVC Message: 16/NOTICE: Client PC is going into suspend mode (Sleep, Hibernate, etc)..
    ```



=== "test_vpn_session_007"

    ```
	%ASA-6-722022: Group <EXAMPLE> User <user1> IP <192.0.2.10> UDP SVC connection established without compression
    ```



=== "test_vpn_session_008"

    ```
	%ASA-6-722023: Group <EXAMPLE> User <Username> IP <1.1.1.1> TCP SVC connection terminated without compression
    ```



=== "test_vpn_session_009"

    ```
	%ASA-6-722023: Group <EXAMPLE> User <Username> IP <1.1.1.1> UDP SVC connection terminated without compression
    ```



=== "test_vpn_session_010"

    ```
	%ASA-5-722028: Group <EXAMPLE> User <Username> IP <1.1.1.1> Stale SVC connection closed.
    ```



=== "test_vpn_session_011"

    ```
	%ASA-5-722032: Group <EXAMPLE> User <Username> IP <1.1.1.1> New UDP SVC connection replacing old connection.
    ```



=== "test_vpn_session_012"

    ```
	%ASA-5-722033: Group <EXAMPLE> User <Username> IP <1.1.1.1> First TCP SVC connection established for SVC session.
    ```



=== "test_vpn_session_013"

    ```
	%ASA-5-722034: Group <EXAMPLE> User <Username> IP <1.1.1.1> New TCP SVC connection, no existing connection.
    ```



=== "test_vpn_session_014"

    ```
	%ASA-4-722037: Group <EXAMPLE> User <Username> IP <1.1.1.1> SVC closing connection: Transport closing.
    ```



=== "test_vpn_session_015"

    ```
	%ASA-6-722051: (WebVPN-Primary) WebVPN session for client user admin, IP 1.1.1.1 has been created.
    ```



=== "test_vpn_session_016"

    ```
	%FTD-4-722051: Group <EXAMPLE> User <Username> IP <2.2.2.2> IPv4 Address <1.1.1.1> IPv6 address <::> assigned to session
    ```



=== "test_vpn_session_017"

    ```
	%ASA-6-737016: IPAA: Freeing local pool address 1.1.1.1
    ```



=== "test_vpn_session_018"

    ```
	Group <EXAMPLE> User <Username> IP <1.1.1.1> AnyConnect session lost connection. Waiting to resume.
    ```



=== "test_vpn_session_019"

    ```
	Group <EXAMPLE> User <Username> IP <2.2.2.2> IPv4 Address <1.1.1.1> IPv6 address <::> assigned to session
    ```



=== "test_vpn_session_020"

    ```
	Group <EXAMPLE> User <Username> IP <1.1.1.1> IPv4 Address <> IPv6 address <fe80:0011:2233:4455:6677:8899:aabb:ccdd> assigned to session
    ```



=== "test_vpn_session_021"

    ```
	Group <EXAMPLE> User <Username> IP <1.1.1.1> SVC closing connection: DPD failure.
    ```



=== "test_vpn_session_022"

    ```
	Group <EXAMPLE> User <Username> IP <1.1.1.1> Client Type: Cisco AnyConnect VPN Agent for Windows 4.10.07061
    ```



=== "test_vpn_session_023"

    ```
	 Group <EXAMPLE> User <Username> IP <1.1.1.1> Client Type: Cisco AnyConnect VPN Agent for Windows 4.10.07061
    ```



=== "test_vpn_session_024"

    ```
	Group = EXAMPLE, Username = Username, IP = 1.1.1.1, Session disconnected. Session Type: SSL, Duration: 6h:33m:18s, Bytes xmt: 220870890, Bytes rcv: 57125392, Reason: Idle Timeout
    ```



=== "test_vpn_session_025"

    ```
	TunnelGroup <REDACTED> GroupPolicy <EXAMPLE> User <Username> IP <1.1.1.1> No IPv6 address available for SVC connection
    ```



=== "test_vpn_session_026"

    ```
	Tunnel group search using certificate maps failed for peer certificate: serial number: 111111111111111111111111, subject name: UID=U11111111,CN=JOHN DOE,OU=Unit,O=URAAA,C=US, issuer_name: CN=Admin,OU=Unit,O=Example,C=US.
    ```



