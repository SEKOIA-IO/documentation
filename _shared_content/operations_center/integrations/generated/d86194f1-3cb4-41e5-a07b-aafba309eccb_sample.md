
### Raw Events Samples { data-search-exclude }

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


=== "datastream_test_event"


    ```json
	{
        "@timestamp": "2026-12-10T08:00:00Z",
        "message": "VirtualMetric DataStream test event",
        "event": {
            "kind": "event",
            "category": [
                "host"
            ],
            "type": [
                "info"
            ],
            "dataset": "virtualmetric.test"
        },
        "observer": {
            "vendor": "VirtualMetric",
            "product": "DataStream"
        }
    }
    ```



=== "ecs_client_and_server"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "client": {
            "bytes": 3652,
            "ip": "10.1.100.11",
            "mac": "02-00-5E-00-53-01",
            "port": 54190
        },
        "event": {
            "action": "pass",
            "category": [
                "network"
            ],
            "kind": "event",
            "outcome": "success",
            "type": [
                "connection"
            ]
        },
        "log": {
            "level": "info",
            "logger": "filterlog",
            "syslog": {
                "hostname": "HOST1",
                "priority": 134
            }
        },
        "message": "pass tcp 10.1.100.11:54190 > 203.0.113.35:443",
        "network": {
            "transport": "tcp",
            "type": "ipv4"
        },
        "observer": {
            "name": "HOST1",
            "product": "pfSense",
            "type": "firewall",
            "vendor": "netgate"
        },
        "related": {
            "ip": [
                "10.1.100.11",
                "203.0.113.35"
            ]
        },
        "server": {
            "bytes": 146668,
            "ip": "203.0.113.35",
            "port": 443
        },
        "user": {
            "domain": "ACME",
            "id": "S-1-2-3",
            "name": "User1"
        }
    }
    ```



=== "fortigate_traffic"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "asim": {
            "event_type": "NetworkSession"
        },
        "destination": {
            "bytes": 146668,
            "geo": {
                "country": "United States"
            },
            "interface": "port11",
            "ip": "203.0.113.35",
            "packets": 105,
            "port": 443
        },
        "dst": {
            "zone": "undefined"
        },
        "dvc": {
            "original": {
                "action": "close"
            }
        },
        "event": {
            "action": "close",
            "category": [
                "network"
            ],
            "count": 1,
            "duration": 2,
            "end": "2025-09-18T14:58:29Z",
            "kind": "event",
            "original": {
                "severity": "3"
            },
            "outcome": "success",
            "schema": "NetworkSession",
            "schema_version": "0.2.3",
            "severity": 0,
            "start": "2025-09-18T14:58:29Z",
            "type": [
                "connection"
            ]
        },
        "log": {
            "level": "informational"
        },
        "network": {
            "bytes": 150320,
            "packets": 163,
            "rule": {
                "number": 1
            },
            "transport": "tcp",
            "type": "ipv4"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "type": "Other",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "source": {
            "bytes": 3652,
            "geo": {
                "country": "Reserved"
            },
            "interface": "port12",
            "ip": "10.1.100.11",
            "packets": 58,
            "port": 54190
        },
        "src": {
            "zone": "undefined"
        }
    }
    ```



=== "fortigate_traffic_allowed"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "asim": {
            "dvc_action": "Allow",
            "event_type": "NetworkSession"
        },
        "destination": {
            "bytes": 122,
            "geo": {
                "country": "United States"
            },
            "interface": "port11",
            "ip": "203.0.113.35",
            "packets": 1,
            "port": 53
        },
        "dst": {
            "zone": "undefined"
        },
        "dvc": {
            "original": {
                "action": "accept"
            }
        },
        "event": {
            "action": "accept",
            "category": [
                "network"
            ],
            "count": 1,
            "duration": 180,
            "end": "2025-09-18T14:58:29Z",
            "kind": "event",
            "original": {
                "severity": "3"
            },
            "outcome": "success",
            "schema": "NetworkSession",
            "schema_version": "0.2.3",
            "severity": 0,
            "start": "2025-09-18T14:58:29Z",
            "type": [
                "connection",
                "allowed"
            ]
        },
        "log": {
            "level": "informational"
        },
        "message": "traffic:forward accept",
        "network": {
            "bytes": 196,
            "packets": 2,
            "rule": {
                "number": 1
            },
            "transport": "udp",
            "type": "ipv4"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "type": "Other",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "source": {
            "bytes": 74,
            "geo": {
                "country": "Reserved"
            },
            "interface": "port12",
            "ip": "10.1.100.11",
            "packets": 1,
            "port": 54190
        },
        "src": {
            "zone": "undefined"
        }
    }
    ```



=== "fortigate_traffic_cef"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "additional": {
            "extensions": "FTNTFGTdstcountry=United States;FTNTFGTduration=2;FTNTFGTpolicyid=1;FTNTFGTrcvdpkt=105;FTNTFGTsentpkt=58;FTNTFGTsrccountry=Reserved"
        },
        "cef": {
            "device_event_category": "traffic:forward",
            "name": "traffic:forward close"
        },
        "destination": {
            "bytes": 146668,
            "interface": "port11",
            "ip": "203.0.113.35",
            "port": 443
        },
        "event": {
            "action": "close",
            "code": "00013",
            "extid": "402",
            "severity": 3
        },
        "log": {
            "syslog": {
                "hostname": "datastream"
            }
        },
        "message": "traffic:forward close",
        "network": {
            "protocol": "https",
            "transport": "tcp"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "simplified": {
            "device": {
                "action": "close"
            }
        },
        "source": {
            "bytes": 3652,
            "interface": "port12",
            "ip": "10.1.100.11",
            "nat": {
                "ip": "172.16.200.1",
                "port": 54190
            },
            "port": 54190
        }
    }
    ```



=== "fortigate_traffic_cef_elastic_pack"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "additional": {
            "extensions": "FTNTFGTdstcountry=United States;FTNTFGTduration=2;FTNTFGTpolicyid=1;FTNTFGTrcvdpkt=105;FTNTFGTsentpkt=58;FTNTFGTsrccountry=Reserved"
        },
        "destination": {
            "bytes": 146668,
            "interface": "port11",
            "ip": "203.0.113.35",
            "port": 443
        },
        "device": {
            "host": "datastream",
            "name": "traffic:forward close"
        },
        "event": {
            "action": "close",
            "category": "traffic:forward",
            "code": "00013",
            "extid": "402",
            "severity": "3"
        },
        "network": {
            "protocol": "HTTPS",
            "transport": "6"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "simplified": {
            "device": {
                "action": "close"
            }
        },
        "source": {
            "bytes": 3652,
            "interface": "port12",
            "ip": "10.1.100.11",
            "nat": {
                "ip": "172.16.200.1",
                "port": 54190
            },
            "port": 54190
        }
    }
    ```



=== "fortigate_traffic_denied"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "asim": {
            "dvc_action": "Deny",
            "event_type": "NetworkSession"
        },
        "destination": {
            "bytes": 0,
            "geo": {
                "country": "United States"
            },
            "interface": "port11",
            "ip": "203.0.113.35",
            "packets": 0,
            "port": 23
        },
        "dst": {
            "zone": "undefined"
        },
        "dvc": {
            "original": {
                "action": "deny"
            }
        },
        "event": {
            "action": "deny",
            "category": [
                "network"
            ],
            "count": 1,
            "duration": 0,
            "end": "2025-09-18T14:58:29Z",
            "kind": "event",
            "original": {
                "severity": "3"
            },
            "outcome": "failure",
            "schema": "NetworkSession",
            "schema_version": "0.2.3",
            "severity": 0,
            "start": "2025-09-18T14:58:29Z",
            "type": [
                "connection",
                "denied"
            ]
        },
        "log": {
            "level": "informational"
        },
        "message": "traffic:forward deny",
        "network": {
            "bytes": 0,
            "packets": 0,
            "rule": {
                "number": 0
            },
            "transport": "tcp",
            "type": "ipv4"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "type": "Other",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "source": {
            "bytes": 0,
            "geo": {
                "country": "Reserved"
            },
            "interface": "port12",
            "ip": "10.1.100.11",
            "packets": 0,
            "port": 54190
        },
        "src": {
            "zone": "undefined"
        }
    }
    ```



=== "fortigate_traffic_denied_cef"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "additional": {
            "extensions": "FTNTFGTdstcountry=United States;FTNTFGTsrccountry=Reserved"
        },
        "cef": {
            "device_event_category": "traffic:forward",
            "name": "traffic:forward deny"
        },
        "destination": {
            "interface": "port11",
            "ip": "203.0.113.35",
            "port": 23
        },
        "event": {
            "action": "deny",
            "code": "00013",
            "extid": "403",
            "severity": 3
        },
        "log": {
            "syslog": {
                "hostname": "datastream"
            }
        },
        "message": "traffic:forward deny",
        "network": {
            "protocol": "telnet",
            "transport": "tcp"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "simplified": {
            "device": {
                "action": "deny"
            }
        },
        "source": {
            "interface": "port12",
            "ip": "10.1.100.11",
            "port": 54190
        }
    }
    ```



=== "fortigate_traffic_denied_elastic_pack"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "destination": {
            "bytes": 0,
            "geo": {
                "country": "United States"
            },
            "interface": "port11",
            "ip": "203.0.113.35",
            "packets": 0,
            "port": 443
        },
        "device": {
            "name": "datastream"
        },
        "dst": {
            "zone": "undefined"
        },
        "dvc": {
            "original": {
                "action": "deny"
            }
        },
        "event": {
            "count": 1,
            "end": "2025-09-18T14:58:29Z",
            "original": {
                "severity": "3"
            },
            "outcome": "Failure",
            "schema": "NetworkSession",
            "schema_version": "0.2.3",
            "severity": "Informational",
            "start": "2025-09-18T14:58:29Z",
            "type": "NetworkSession",
            "action": "Deny"
        },
        "message": "traffic:forward deny",
        "network": {
            "bytes": 0,
            "packets": 0,
            "protocol": "TCP",
            "rule": {
                "number": 0
            },
            "transport": "IPv4"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "vendor": "Fortinet",
            "version": "v6.0.3",
            "type": "Other"
        },
        "source": {
            "bytes": 0,
            "geo": {
                "country": "Reserved"
            },
            "interface": "port12",
            "ip": "10.1.100.11",
            "packets": 0,
            "port": 54190
        },
        "src": {
            "zone": "undefined"
        }
    }
    ```



=== "fortigate_traffic_elastic_pack"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "destination": {
            "bytes": 146668,
            "geo": {
                "country": "United States"
            },
            "interface": "port11",
            "ip": "203.0.113.35",
            "packets": 105,
            "port": 443
        },
        "device": {
            "name": "datastream"
        },
        "dst": {
            "zone": "undefined"
        },
        "dvc": {
            "original": {
                "action": "close"
            }
        },
        "event": {
            "count": 1,
            "duration": 2,
            "end": "2025-09-18T14:58:29Z",
            "original": {
                "severity": "3"
            },
            "outcome": "Success",
            "schema": "NetworkSession",
            "schema_version": "0.2.3",
            "severity": "Informational",
            "start": "2025-09-18T14:58:29Z",
            "type": "NetworkSession"
        },
        "message": "traffic:forward close",
        "network": {
            "bytes": 150320,
            "packets": 163,
            "protocol": "TCP",
            "rule": {
                "number": 1
            },
            "transport": "IPv4"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "vendor": "Fortinet",
            "version": "v6.0.3",
            "type": "Other"
        },
        "source": {
            "bytes": 3652,
            "geo": {
                "country": "Reserved"
            },
            "interface": "port12",
            "ip": "10.1.100.11",
            "packets": 58,
            "port": 54190
        },
        "src": {
            "zone": "undefined"
        }
    }
    ```



=== "fortigate_traffic_reset_elastic_pack"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "destination": {
            "bytes": 146668,
            "geo": {
                "country": "United States"
            },
            "interface": "port11",
            "ip": "203.0.113.35",
            "packets": 105,
            "port": 443
        },
        "device": {
            "name": "datastream"
        },
        "dst": {
            "zone": "undefined"
        },
        "dvc": {
            "original": {
                "action": "client-rst"
            }
        },
        "event": {
            "count": 1,
            "duration": 2,
            "end": "2025-09-18T14:58:29Z",
            "original": {
                "severity": "3"
            },
            "outcome": "Success",
            "schema": "NetworkSession",
            "schema_version": "0.2.3",
            "severity": "Informational",
            "start": "2025-09-18T14:58:29Z",
            "type": "NetworkSession",
            "action": "Reset Source"
        },
        "message": "traffic:forward client-rst",
        "network": {
            "bytes": 150320,
            "packets": 163,
            "protocol": "TCP",
            "rule": {
                "number": 1
            },
            "transport": "IPv4"
        },
        "observer": {
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "vendor": "Fortinet",
            "version": "v6.0.3",
            "type": "Other"
        },
        "source": {
            "bytes": 3652,
            "geo": {
                "country": "Reserved"
            },
            "interface": "port12",
            "ip": "10.1.100.11",
            "packets": 58,
            "port": 54190
        },
        "src": {
            "zone": "undefined"
        }
    }
    ```



=== "fortigate_webfilter_blocked"


    ```json
	{
        "@timestamp": "2025-09-18T14:58:29Z",
        "asim": {
            "dvc_action": "Deny",
            "event_type": "HTTPsession"
        },
        "destination": {
            "bytes": 0,
            "hostname": "www.example.com",
            "ip": "198.51.100.15",
            "port": 80,
            "user": {
                "name": "bob"
            }
        },
        "dst": {
            "username": {
                "type": "Simple"
            }
        },
        "dvc": {
            "original": {
                "action": "blocked"
            }
        },
        "event": {
            "action": "blocked",
            "category": [
                "web"
            ],
            "count": 1,
            "end": "2025-09-18T14:58:29Z",
            "kind": "event",
            "original": {
                "severity": "4"
            },
            "outcome": "failure",
            "reason": "NA",
            "schema": "WebSession",
            "schema_version": "0.2.6",
            "severity": 0,
            "start": "2025-09-18T14:58:29Z",
            "type": [
                "access"
            ]
        },
        "log": {
            "level": "low"
        },
        "network": {
            "bytes": 96,
            "packets": 0,
            "transport": "tcp",
            "type": "ipv4"
        },
        "observer": {
            "hostname": "datastream",
            "name": "FGT60FTK00000001",
            "product": "Fortigate",
            "type": "Other",
            "vendor": "Fortinet",
            "version": "v6.0.3"
        },
        "rule": {
            "category": "Malicious Websites",
            "number": 1
        },
        "source": {
            "bytes": 96,
            "ip": "10.1.100.11",
            "port": 59194
        },
        "threat": {
            "original": {
                "risk": {
                    "level": "60"
                }
            }
        },
        "url": {
            "domain": "www.example.com",
            "original": "/index.html",
            "path": "/index.html"
        }
    }
    ```



=== "linux_syslog"


    ```json
	{
        "@timestamp": "2025-11-25T12:44:35+03:00",
        "event": {
            "created": "2025-11-25T12:46:03.952574516+03:00",
            "dataset": "system.syslog",
            "original": "Nov 25 12:44:35 linux01 systemd-logind[932]: New session 5 of user root."
        },
        "host": {
            "architecture": "amd64",
            "hostname": "linux01.example.com",
            "ip": [
                "192.168.1.45"
            ],
            "mac": [
                "02:00:5e:00:53:01"
            ],
            "name": "linux01.example.com",
            "os": {
                "family": "debian",
                "kernel": "6.8.0-49-generic",
                "name": "Ubuntu",
                "platform": "ubuntu",
                "type": "linux",
                "version": "24.04"
            }
        },
        "input": {
            "type": "log"
        },
        "log": {
            "file": {
                "path": "/var/log/messages"
            }
        },
        "message": "New session 5 of user root.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "process": {
            "name": "systemd-logind",
            "pid": 932
        }
    }
    ```



=== "windows_104_log_cleared_all_route"


    ```json
	{
        "@timestamp": "2020-07-31T19:45:00Z",
        "event": {
            "code": "104",
            "id": 38953,
            "kind": "event",
            "provider": "Microsoft-Windows-Eventlog"
        },
        "execution": {
            "process_id": 1344,
            "thread_id": 4120
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 4,
            "source": "Microsoft-Windows-Eventlog"
        },
        "message": "The Application log file was cleared.",
        "message_summary": "The Application log file was cleared.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {
            "domain": "ACME",
            "full_name": "ACME\\User1",
            "id": "S-1-2-3",
            "name": "User1",
            "type": "User"
        },
        "winlog": {
            "channel": "System",
            "keywords_raw": "0x8000000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{fc65ddd8-d6ef-4962-83d5-6e5cfe9ce148}",
            "provider_name": "Microsoft-Windows-Eventlog",
            "record_id": 38953,
            "task": "Log clear",
            "task_raw": 104,
            "user_data": {
                "Channel": "Application",
                "ClientProcessId": "8384",
                "ClientProcessStartKey": "3096224743868699",
                "SubjectDomainName": "ACME",
                "SubjectUserName": "User1"
            },
            "version": 1
        }
    }
    ```



=== "windows_1102_audit_log_cleared"


    ```json
	{
        "@timestamp": "2025-06-04T12:37:49.9599491Z",
        "acting": {
            "app": {
                "type": "Process"
            }
        },
        "actor": {
            "session": {
                "id": "5250618"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "Delete"
        },
        "event": {
            "action": "Delete",
            "category": [
                "configuration"
            ],
            "code": "1102",
            "count": 1,
            "end": "2025-06-04T12:37:49.9599491Z",
            "kind": "event",
            "outcome": "success",
            "schema": "AuditEvent",
            "schema_version": "0.1.0",
            "start": "2025-06-04T12:37:49.9599491Z",
            "type": [
                "deletion"
            ]
        },
        "object": {
            "type": "Event Log"
        },
        "observer": {
            "hostname": "HOST1",
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "operation": "Delete Logs",
        "user": {
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_1102_audit_log_cleared_all_route"


    ```json
	{
        "@timestamp": "2025-06-04T12:37:49.9599491Z",
        "event": {
            "code": "1102",
            "id": 1072816,
            "kind": "event",
            "original": "<Record>\n  <API></API>\n  <XML></XML>\n  <System>\n    <TimeCreated>\n      <SystemTime>2025-06-04T12:37:49.9599491Z</SystemTime>\n    </TimeCreated>\n    <Provider Name=\"Microsoft-Windows-Eventlog\" Guid=\"{fc65ddd8-d6ef-4962-83d5-6e5cfe9ce148}\" EventSourceName=\"\"></Provider>\n    <Correlation ActivityID=\"\" RelatedActivityID=\"\"></Correlation>\n  </System>\n  <RenderingInfo>\n    <Opcode>Info</Opcode>\n    <Task>Log clear</Task>\n    <Level>Information</Level>\n    <Message>The audit log was cleared.&#xA;Subject:&#xA;&#x9;Security ID:&#x9;S-1-2-3&#xA;&#x9;Account Name:&#x9;User1&#xA;&#x9;Domain Name:&#x9;HOST1&#xA;&#x9;Logon ID:&#x9;0x501E3A</Message>\n  </RenderingInfo>\n  <ProcessingErrorData>\n    <DataItemName></DataItemName>\n  </ProcessingErrorData>\n  <System>\n    <Channel>Security</Channel>\n    <Computer>HOST1</Computer>\n  </System>\n  <RenderErr></RenderErr>\n  <System>\n    <Security UserID=\"\">\n      <Name></Name>\n      <Domain></Domain>\n      <Type>0</Type>\n    </Security>\n  </System>\n  <UserData>\n    <Name></Name>\n    <Pairs>\n      <Key>SubjectUserSid</Key>\n      <Value>S-1-2-3</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectUserName</Key>\n      <Value>User1</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectDomainName</Key>\n      <Value>HOST1</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectLogonId</Key>\n      <Value>0x501e3a</Value>\n    </Pairs>\n    <Pairs>\n      <Key>ClientProcessId</Key>\n      <Value>14104</Value>\n    </Pairs>\n    <Pairs>\n      <Key>ClientProcessStartKey</Key>\n      <Value>56576470318907552</Value>\n    </Pairs>\n  </UserData>\n  <EventData></EventData>\n  <RenderingInfo>\n    <Keywords>\n      <Keyword>Audit Success</Keyword>\n    </Keywords>\n  </RenderingInfo>\n  <System>\n    <EventRecordID>1072816</EventRecordID>\n    <Keywords>4620693217682128896</Keywords>\n    <Execution ProcessID=\"1300\" ThreadID=\"11692\" ProcessorID=\"0\" SessionID=\"0\" KernelTime=\"0\" UserTime=\"0\" ProcessorTime=\"0\"></Execution>\n    <EventID Qualifiers=\"0\">1102</EventID>\n  </System>\n  <ProcessingErrorData>\n    <ErrorCode>0</ErrorCode>\n  </ProcessingErrorData>\n  <System>\n    <Task>104</Task>\n    <Level>4</Level>\n    <Version>1</Version>\n    <Opcode>0</Opcode>\n  </System>\n</Record>",
            "outcome": "success",
            "provider": "Microsoft-Windows-Eventlog"
        },
        "execution": {
            "process_id": 1300,
            "thread_id": 11692
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Eventlog"
        },
        "message": "The audit log was cleared.",
        "message_details": "{\"Subject\":{\"Account Name\":\"User1\",\"Domain Name\":\"HOST1\",\"Logon ID\":\"0x501E3A\",\"Security ID\":\"S-1-2-3\"}}",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "keywords": "Audit Success",
            "opcode": "Info",
            "provider_guid": "{fc65ddd8-d6ef-4962-83d5-6e5cfe9ce148}",
            "provider_name": "Microsoft-Windows-Eventlog",
            "record_id": 1072816,
            "task": "Log clear",
            "task_raw": 12,
            "user_data": {
                "ClientProcessId": "14104",
                "ClientProcessStartKey": "56576470318907552",
                "SubjectDomainName": "HOST1",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3"
            }
        }
    }
    ```



=== "windows_4624_logon_success"


    ```json
	{
        "@timestamp": "2025-06-17T20:37:03.8145258Z",
        "actor": {
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "Service",
            "event_type": "Logon"
        },
        "destination": {
            "user": {
                "id": "S-1-5-18",
                "name": "NT AUTHORITY\\SYSTEM",
                "roles": "System"
            }
        },
        "event": {
            "action": "Logon",
            "category": [
                "authentication"
            ],
            "code": "4624",
            "count": 1,
            "end": "2025-06-17T20:37:03.8145258Z",
            "kind": "event",
            "outcome": "success",
            "schema": "Authentication",
            "schema_version": "0.1.0",
            "start": "2025-06-17T20:37:03.8145258Z",
            "type": [
                "start"
            ]
        },
        "logon": {
            "protocol": "Negotiate"
        },
        "observer": {
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "source": {
            "hostname": "-",
            "ip": "-"
        },
        "src": {
            "dvc": {
                "os": "Windows"
            },
            "hostname": "-"
        },
        "target": {
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            },
            "username": {
                "type": "Windows"
            }
        },
        "user": {
            "id": "S-1-5-18",
            "name": "ACME\\UserName01$",
            "type": "Machine",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4624_logon_success_all_route"


    ```json
	{
        "@timestamp": "2025-06-04T12:38:26.6879019Z",
        "event": {
            "code": "4624",
            "id": 1072817,
            "kind": "event",
            "original": "<Record>\n  <API></API>\n  <XML></XML>\n  <System>\n    <TimeCreated>\n      <SystemTime>2025-06-04T12:38:26.6879019Z</SystemTime>\n    </TimeCreated>\n    <Provider Name=\"Microsoft-Windows-Security-Auditing\" Guid=\"{54849625-5478-4994-a5ba-3e3b0328c30d}\" EventSourceName=\"\"></Provider>\n    <Correlation ActivityID=\"{2f02159b-d51f-0002-3016-022f1fd5db01}\" RelatedActivityID=\"\"></Correlation>\n  </System>\n  <RenderingInfo>\n    <Opcode>Info</Opcode>\n    <Task>Logon</Task>\n    <Level>Information</Level>\n    <Message>An account was successfully logged on.&#xA;&#xA;Subject:&#xA;&#x9;Security ID:&#x9;&#x9;S-1-5-18&#xA;&#x9;Account Name:&#x9;&#x9;UserName01$&#xA;&#x9;Account Domain:&#x9;&#x9;ACME&#xA;&#x9;Logon ID:&#x9;&#x9;0x3E7&#xA;&#xA;Logon Information:&#xA;&#x9;Logon Type:&#x9;&#x9;5&#xA;&#x9;Restricted Admin Mode:&#x9;-&#xA;&#x9;Virtual Account:&#x9;&#x9;No&#xA;&#x9;Elevated Token:&#x9;&#x9;Yes&#xA;&#xA;Impersonation Level:&#x9;&#x9;Impersonation&#xA;&#xA;New Logon:&#xA;&#x9;Security ID:&#x9;&#x9;S-1-5-18&#xA;&#x9;Account Name:&#x9;&#x9;SYSTEM&#xA;&#x9;Account Domain:&#x9;&#x9;NT AUTHORITY&#xA;&#x9;Logon ID:&#x9;&#x9;0x3E7&#xA;&#x9;Linked Logon ID:&#x9;&#x9;0x0&#xA;&#x9;Network Account Name:&#x9;-&#xA;&#x9;Network Account Domain:&#x9;-&#xA;&#x9;Logon GUID:&#x9;&#x9;{00000000-0000-0000-0000-000000000000}&#xA;&#xA;Process Information:&#xA;&#x9;Process ID:&#x9;&#x9;0x398&#xA;&#x9;Process Name:&#x9;&#x9;C:\\Windows\\System32\\services.exe&#xA;&#xA;Network Information:&#xA;&#x9;Workstation Name:&#x9;-&#xA;&#x9;Source Network Address:&#x9;-&#xA;&#x9;Source Port:&#x9;&#x9;-&#xA;&#xA;Detailed Authentication Information:&#xA;&#x9;Logon Process:&#x9;&#x9;Advapi  &#xA;&#x9;Authentication Package:&#x9;Negotiate&#xA;&#x9;Transited Services:&#x9;-&#xA;&#x9;Package Name (NTLM only):&#x9;-&#xA;&#x9;Key Length:&#x9;&#x9;0&#xA;&#xA;This event is generated when a logon session is created. It is generated on the computer that was accessed.&#xA;&#xA;The subject fields indicate the account on the local system which requested the logon. This is most commonly a service such as the Server service, or a local process such as Winlogon.exe or Services.exe.&#xA;&#xA;The logon type field indicates the kind of logon that occurred. The most common types are 2 (interactive) and 3 (network).&#xA;&#xA;The New Logon fields indicate the account for whom the new logon was created, i.e. the account that was logged on.&#xA;&#xA;The network fields indicate where a remote logon request originated. Workstation name is not always available and may be left blank in some cases.&#xA;&#xA;The impersonation level field indicates the extent to which a process in the logon session can impersonate.&#xA;&#xA;The authentication information fields provide detailed information about this specific logon request.&#xA;&#x9;- Logon GUID is a unique identifier that can be used to correlate this event with a KDC event.&#xA;&#x9;- Transited services indicate which intermediate services have participated in this logon request.&#xA;&#x9;- Package name indicates which sub-protocol was used among the NTLM protocols.&#xA;&#x9;- Key length indicates the length of the generated session key. This will be 0 if no session key was requested.</Message>\n  </RenderingInfo>\n  <ProcessingErrorData>\n    <DataItemName></DataItemName>\n  </ProcessingErrorData>\n  <System>\n    <Channel>Security</Channel>\n    <Computer>HOST1</Computer>\n  </System>\n  <RenderErr></RenderErr>\n  <System>\n    <Security UserID=\"\">\n      <Name></Name>\n      <Domain></Domain>\n      <Type>0</Type>\n    </Security>\n  </System>\n  <UserData>\n    <Name></Name>\n  </UserData>\n  <EventData>\n    <Pairs>\n      <Key>SubjectUserSid</Key>\n      <Value>S-1-5-18</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectUserName</Key>\n      <Value>UserName01$</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectDomainName</Key>\n      <Value>ACME</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectLogonId</Key>\n      <Value>0x3e7</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetUserSid</Key>\n      <Value>S-1-5-18</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetUserName</Key>\n      <Value>SYSTEM</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetDomainName</Key>\n      <Value>NT AUTHORITY</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetLogonId</Key>\n      <Value>0x3e7</Value>\n    </Pairs>\n    <Pairs>\n      <Key>LogonType</Key>\n      <Value>5</Value>\n    </Pairs>\n    <Pairs>\n      <Key>LogonProcessName</Key>\n      <Value>Advapi  </Value>\n    </Pairs>\n    <Pairs>\n      <Key>AuthenticationPackageName</Key>\n      <Value>Negotiate</Value>\n    </Pairs>\n    <Pairs>\n      <Key>WorkstationName</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>LogonGuid</Key>\n      <Value>{00000000-0000-0000-0000-000000000000}</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TransmittedServices</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>LmPackageName</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>KeyLength</Key>\n      <Value>0</Value>\n    </Pairs>\n    <Pairs>\n      <Key>ProcessId</Key>\n      <Value>0x398</Value>\n    </Pairs>\n    <Pairs>\n      <Key>ProcessName</Key>\n      <Value>C:\\Windows\\System32\\services.exe</Value>\n    </Pairs>\n    <Pairs>\n      <Key>IpAddress</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>IpPort</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>ImpersonationLevel</Key>\n      <Value>%%1833</Value>\n    </Pairs>\n    <Pairs>\n      <Key>RestrictedAdminMode</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetOutboundUserName</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetOutboundDomainName</Key>\n      <Value>-</Value>\n    </Pairs>\n    <Pairs>\n      <Key>VirtualAccount</Key>\n      <Value>%%1843</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetLinkedLogonId</Key>\n      <Value>0x0</Value>\n    </Pairs>\n    <Pairs>\n      <Key>ElevatedToken</Key>\n      <Value>%%1842</Value>\n    </Pairs>\n  </EventData>\n  <RenderingInfo>\n    <Keywords>\n      <Keyword>Audit Success</Keyword>\n    </Keywords>\n  </RenderingInfo>\n  <System>\n    <EventRecordID>1072817</EventRecordID>\n    <Keywords>9232379236109516800</Keywords>\n    <Execution ProcessID=\"944\" ThreadID=\"14432\" ProcessorID=\"0\" SessionID=\"0\" KernelTime=\"0\" UserTime=\"0\" ProcessorTime=\"0\"></Execution>\n    <EventID Qualifiers=\"0\">4624</EventID>\n  </System>\n  <ProcessingErrorData>\n    <ErrorCode>0</ErrorCode>\n  </ProcessingErrorData>\n  <System>\n    <Task>12544</Task>\n    <Level>0</Level>\n    <Version>2</Version>\n    <Opcode>0</Opcode>\n  </System>\n</Record>",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 944,
            "thread_id": 14432
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "An account was successfully logged on.",
        "message_details": "{\"Additional Context\":[\"This event is generated when a logon session is created. It is generated on the computer that was accessed.\",\"The subject fields indicate the account on the local system which requested the logon. This is most commonly a service such as the Server service, or a local process such as Winlogon.exe or Services.exe.\",\"The logon type field indicates the kind of logon that occurred. The most common types are 2 (interactive) and 3 (network).\",\"The New Logon fields indicate the account for whom the new logon was created, i.e. the account that was logged on.\",\"The network fields indicate where a remote logon request originated. Workstation name is not always available and may be left blank in some cases.\",\"The impersonation level field indicates the extent to which a process in the logon session can impersonate.\",\"The authentication information fields provide detailed information about this specific logon request.\",\"- Logon GUID is a unique identifier that can be used to correlate this event with a KDC event.\",\"- Transited services indicate which intermediate services have participated in this logon request.\",\"- Package name indicates which sub-protocol was used among the NTLM protocols.\",\"- Key length indicates the length of the generated session key. This will be 0 if no session key was requested.\"],\"Detailed Authentication Information\":{\"Authentication Package\":\"Negotiate\",\"Key Length\":\"0\",\"Logon Process\":\"Advapi\",\"Package Name (NTLM only)\":\"-\",\"Transited Services\":\"-\"},\"Impersonation Level\":\"Impersonation\",\"Logon Information\":{\"Elevated Token\":\"Yes\",\"Logon Type\":\"5\",\"Restricted Admin Mode\":\"-\",\"Virtual Account\":\"No\"},\"Network Information\":{\"Source Network Address\":\"-\",\"Source Port\":\"-\",\"Workstation Name\":\"-\"},\"New Logon\":{\"Account Domain\":\"NT AUTHORITY\",\"Account Name\":\"SYSTEM\",\"Linked Logon ID\":\"0x0\",\"Logon GUID\":\"{00000000-0000-0000-0000-000000000000}\",\"Logon ID\":\"0x3E7\",\"Network Account Domain\":\"-\",\"Network Account Name\":\"-\",\"Security ID\":\"S-1-5-18\"},\"Process Information\":{\"Process ID\":\"0x398\",\"Process Name\":\"C:\\\\Windows\\\\System32\\\\services.exe\"},\"Subject\":{\"Account Domain\":\"ACME\",\"Account Name\":\"UserName01$\",\"Logon ID\":\"0x3E7\",\"Security ID\":\"S-1-5-18\"}}",
        "message_summary": "An account was successfully logged on.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "AuthenticationPackageName": "Negotiate",
                "ElevatedToken": "%%1842",
                "ImpersonationLevel": "%%1833",
                "IpAddress": "-",
                "IpPort": "-",
                "KeyLength": "0",
                "LmPackageName": "-",
                "LogonGuid": "{00000000-0000-0000-0000-000000000000}",
                "LogonProcessName": "Advapi  ",
                "LogonType": "5",
                "ProcessId": "0x398",
                "ProcessName": "C:\\Windows\\System32\\services.exe",
                "RestrictedAdminMode": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x3e7",
                "SubjectUserName": "UserName01$",
                "SubjectUserSid": "S-1-5-18",
                "TargetDomainName": "NT AUTHORITY",
                "TargetLinkedLogonId": "0x0",
                "TargetLogonId": "0x3e7",
                "TargetOutboundDomainName": "-",
                "TargetOutboundUserName": "-",
                "TargetUserName": "SYSTEM",
                "TargetUserSid": "S-1-5-18",
                "TransmittedServices": "-",
                "VirtualAccount": "%%1843",
                "WorkstationName": "-"
            },
            "event_data_xml": "<EventData>\n  <Data Name=\"AuthenticationPackageName\">Negotiate</Data>\n  <Data Name=\"ElevatedToken\">%%1842</Data>\n  <Data Name=\"ImpersonationLevel\">%%1833</Data>\n  <Data Name=\"IpAddress\">-</Data>\n  <Data Name=\"IpPort\">-</Data>\n  <Data Name=\"KeyLength\">0</Data>\n  <Data Name=\"LmPackageName\">-</Data>\n  <Data Name=\"LogonGuid\">{00000000-0000-0000-0000-000000000000}</Data>\n  <Data Name=\"LogonProcessName\">Advapi  </Data>\n  <Data Name=\"LogonType\">5</Data>\n  <Data Name=\"ProcessId\">0x398</Data>\n  <Data Name=\"ProcessName\">C:\\Windows\\System32\\services.exe</Data>\n  <Data Name=\"RestrictedAdminMode\">-</Data>\n  <Data Name=\"SubjectDomainName\">ACME</Data>\n  <Data Name=\"SubjectLogonId\">0x3e7</Data>\n  <Data Name=\"SubjectUserName\">UserName01$</Data>\n  <Data Name=\"SubjectUserSid\">S-1-5-18</Data>\n  <Data Name=\"TargetDomainName\">NT AUTHORITY</Data>\n  <Data Name=\"TargetLinkedLogonId\">0x0</Data>\n  <Data Name=\"TargetLogonId\">0x3e7</Data>\n  <Data Name=\"TargetOutboundDomainName\">-</Data>\n  <Data Name=\"TargetOutboundUserName\">-</Data>\n  <Data Name=\"TargetUserName\">SYSTEM</Data>\n  <Data Name=\"TargetUserSid\">S-1-5-18</Data>\n  <Data Name=\"TransmittedServices\">-</Data>\n  <Data Name=\"VirtualAccount\">%%1843</Data>\n  <Data Name=\"WorkstationName\">-</Data>\n</EventData>",
            "keywords": "Audit Success",
            "opcode": "Info",
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1072817,
            "task": "Logon",
            "task_raw": 10
        }
    }
    ```



=== "windows_4625_logon_failure"


    ```json
	{
        "@timestamp": "2025-06-16T18:06:57.5522337Z",
        "actor": {
            "session": {
                "id": "0x0"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "Remote",
            "event_type": "Logon"
        },
        "destination": {
            "user": {
                "id": "S-1-0-0",
                "name": "User1",
                "roles": "Other"
            }
        },
        "event": {
            "action": "Logon",
            "category": [
                "authentication"
            ],
            "code": "4625",
            "count": 1,
            "end": "2025-06-16T18:06:57.5522337Z",
            "kind": "event",
            "original": {
                "result": {
                    "details": "STATUS_NO_SUCH_USER"
                }
            },
            "outcome": "failure",
            "reason": "No such user or password",
            "schema": "Authentication",
            "schema_version": "0.1.0",
            "start": "2025-06-16T18:06:57.5522337Z",
            "type": [
                "start"
            ]
        },
        "logon": {
            "protocol": "NTLM"
        },
        "observer": {
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "source": {
            "ip": "203.0.113.50"
        },
        "src": {
            "dvc": {
                "os": "Windows"
            },
            "hostname": "HOST2"
        },
        "target": {
            "user": {
                "id": {
                    "type": "SID"
                }
            },
            "username": {
                "type": "Simple"
            }
        },
        "user": {
            "id": "S-1-0-0",
            "name": "-",
            "type": "Other",
            "user_type": "Simple"
        }
    }
    ```



=== "windows_4625_logon_failure_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:06:57.5522337Z",
        "event": {
            "code": "4625",
            "id": 1316060,
            "kind": "event",
            "outcome": "failure",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 1736
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "An account failed to log on.\n\nSubject:\n\tSecurity ID:\t\tS-1-0-0\n\tAccount Name:\t\t-\n\tAccount Domain:\t\t-\n\tLogon ID:\t\t0x0\n\nLogon Type:\t\t\t3\n\nAccount For Which Logon Failed:\n\tSecurity ID:\t\tS-1-0-0\n\tAccount Name:\t\tUser1\n\tAccount Domain:\t\t-\n\nFailure Information:\n\tFailure Reason:\t\tUnknown user name or bad password.\n\tStatus:\t\t\t0xC000006D\n\tSub Status:\t\t0xC0000064\n\nProcess Information:\n\tCaller Process ID:\t0x0\n\tCaller Process Name:\t-\n\nNetwork Information:\n\tWorkstation Name:\tHOST2\n\tSource Network Address:\t203.0.113.50\n\tSource Port:\t\t0\n\nDetailed Authentication Information:\n\tLogon Process:\t\tNtLmSsp \n\tAuthentication Package:\tNTLM\n\tTransited Services:\t-\n\tPackage Name (NTLM only):\t-\n\tKey Length:\t\t0\n\nThis event is generated when a logon request fails. It is generated on the computer where access was attempted.\n\nThe Subject fields indicate the account on the local system which requested the logon. This is most commonly a service such as the Server service, or a local process such as Winlogon.exe or Services.exe.\n\nThe Logon Type field indicates the kind of logon that was requested. The most common types are 2 (interactive) and 3 (network).\n\nThe Process Information fields indicate which account and process on the system requested the logon.\n\nThe Network Information fields indicate where a remote logon request originated. Workstation name is not always available and may be left blank in some cases.\n\nThe authentication information fields provide detailed information about this specific logon request.\n\t- Transited services indicate which intermediate services have participated in this logon request.\n\t- Package name indicates which sub-protocol was used among the NTLM protocols.\n\t- Key length indicates the length of the generated session key. This will be 0 if no session key was requested.",
        "message_summary": "An account failed to log on.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "AuthenticationPackageName": "NTLM",
                "FailureReason": "%%2313",
                "IpAddress": "203.0.113.50",
                "IpPort": "0",
                "KeyLength": "0",
                "LmPackageName": "-",
                "LogonProcessName": "NtLmSsp ",
                "LogonType": "3",
                "ProcessId": "0x0",
                "ProcessName": "-",
                "Status": "0xc000006d",
                "SubStatus": "0xc0000064",
                "SubjectDomainName": "-",
                "SubjectLogonId": "0x0",
                "SubjectUserName": "-",
                "SubjectUserSid": "S-1-0-0",
                "TargetDomainName": "-",
                "TargetUserName": "User1",
                "TargetUserSid": "S-1-0-0",
                "TransmittedServices": "-",
                "WorkstationName": "HOST2"
            },
            "keywords": "Audit Failure",
            "keywords_raw": "0x8010000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316060,
            "task": "Logon",
            "task_raw": 12544
        }
    }
    ```



=== "windows_4625_logon_failure_elastic_pack"


    ```json
	{
        "@timestamp": "2025-06-16T18:06:57.5522337Z",
        "actor": {
            "session": {
                "id": "0x0"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "destination": {
            "user": {
                "id": "S-1-0-0",
                "name": "User1",
                "roles": "Other"
            }
        },
        "event": {
            "code": "4625",
            "count": 1,
            "end": "2025-06-16T18:06:57.5522337Z",
            "kind": "Remote",
            "original": {
                "result": {
                    "details": "STATUS_NO_SUCH_USER"
                }
            },
            "outcome": "Failure",
            "reason": "No such user or password",
            "schema": "Authentication",
            "schema_version": "0.1.0",
            "start": "2025-06-16T18:06:57.5522337Z",
            "type": "Logon"
        },
        "logon": {
            "protocol": "NTLM"
        },
        "message": "4625 - An account failed to log on.",
        "observer": {
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "source": {
            "ip": "203.0.113.50"
        },
        "src": {
            "dvc": {
                "os": "Windows"
            },
            "hostname": "HOST2"
        },
        "target": {
            "user": {
                "id": {
                    "type": "SID"
                }
            },
            "username": {
                "type": "Simple"
            }
        },
        "user": {
            "id": "S-1-0-0",
            "name": "-",
            "type": "Other",
            "user_type": "Simple"
        }
    }
    ```



=== "windows_4625_logon_failure_other_user_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:06:57.5522337Z",
        "event": {
            "code": "4625",
            "id": 1316060,
            "kind": "event",
            "outcome": "failure",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 1736
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "An account failed to log on.\n\nSubject:\n\tSecurity ID:\t\tS-1-0-0\n\tAccount Name:\t\t-\n\tAccount Domain:\t\t-\n\tLogon ID:\t\t0x0\n\nLogon Type:\t\t\t3\n\nAccount For Which Logon Failed:\n\tSecurity ID:\t\tS-1-0-0\n\tAccount Name:\t\tUser1\n\tAccount Domain:\t\t-\n\nFailure Information:\n\tFailure Reason:\t\tUnknown user name or bad password.\n\tStatus:\t\t\t0xC000006D\n\tSub Status:\t\t0xC0000064\n\nProcess Information:\n\tCaller Process ID:\t0x0\n\tCaller Process Name:\t-\n\nNetwork Information:\n\tWorkstation Name:\tHOST2\n\tSource Network Address:\t203.0.113.50\n\tSource Port:\t\t0\n\nDetailed Authentication Information:\n\tLogon Process:\t\tNtLmSsp \n\tAuthentication Package:\tNTLM\n\tTransited Services:\t-\n\tPackage Name (NTLM only):\t-\n\tKey Length:\t\t0\n\nThis event is generated when a logon request fails. It is generated on the computer where access was attempted.\n\nThe Subject fields indicate the account on the local system which requested the logon. This is most commonly a service such as the Server service, or a local process such as Winlogon.exe or Services.exe.\n\nThe Logon Type field indicates the kind of logon that was requested. The most common types are 2 (interactive) and 3 (network).\n\nThe Process Information fields indicate which account and process on the system requested the logon.\n\nThe Network Information fields indicate where a remote logon request originated. Workstation name is not always available and may be left blank in some cases.\n\nThe authentication information fields provide detailed information about this specific logon request.\n\t- Transited services indicate which intermediate services have participated in this logon request.\n\t- Package name indicates which sub-protocol was used among the NTLM protocols.\n\t- Key length indicates the length of the generated session key. This will be 0 if no session key was requested.",
        "message_summary": "An account failed to log on.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {
            "domain": "ACME",
            "full_name": "ACME\\User2",
            "id": "S-1-2-3-4",
            "name": "User2",
            "type": "User"
        },
        "winlog": {
            "channel": "Security",
            "event_data": {
                "AuthenticationPackageName": "NTLM",
                "FailureReason": "%%2313",
                "IpAddress": "203.0.113.50",
                "IpPort": "0",
                "KeyLength": "0",
                "LmPackageName": "-",
                "LogonProcessName": "NtLmSsp ",
                "LogonType": "3",
                "ProcessId": "0x0",
                "ProcessName": "-",
                "Status": "0xc000006d",
                "SubStatus": "0xc0000064",
                "SubjectDomainName": "-",
                "SubjectLogonId": "0x0",
                "SubjectUserName": "-",
                "SubjectUserSid": "S-1-0-0",
                "TargetDomainName": "-",
                "TargetUserName": "User1",
                "TargetUserSid": "S-1-0-0",
                "TransmittedServices": "-",
                "WorkstationName": "HOST2"
            },
            "keywords": "Audit Failure",
            "keywords_raw": "0x8010000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316060,
            "task": "Logon",
            "task_raw": 12544
        }
    }
    ```



=== "windows_4634_logoff"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "Remote",
            "event_type": "Logoff"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "ACME\\User2",
                "roles": "Other"
            }
        },
        "event": {
            "action": "Logoff",
            "category": [
                "authentication"
            ],
            "code": "4634",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "Authentication",
            "schema_version": "0.1.0",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "end"
            ]
        },
        "message": "4634 - An account was logged off.",
        "observer": {
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "src": {
            "dvc": {
                "os": "Windows"
            }
        },
        "target": {
            "session": {
                "id": "0xa30975"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            },
            "username": {
                "type": "Windows"
            }
        },
        "user": {
            "user_type": "Simple"
        }
    }
    ```



=== "windows_4634_logoff_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4634",
            "id": 1316208,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "An account was logged off.",
        "message_summary": "An account was logged off.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "LogonType": "3",
                "TargetDomainName": "ACME",
                "TargetLogonId": "0xa30975",
                "TargetUserName": "User2",
                "TargetUserSid": "S-1-2-3-4"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316208,
            "task": "Logoff",
            "task_raw": 12545,
            "version": 0
        }
    }
    ```



=== "windows_4657_registry_value_set"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "session": {
                "id": "0x501e3a"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "RegistryValueSet"
        },
        "event": {
            "action": "RegistryValueSet",
            "category": [
                "registry"
            ],
            "code": "4657",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "RegistryEvent",
            "schema_version": "0.1",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "change"
            ]
        },
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "process": {
            "name": "C:\\Windows\\regedit.exe",
            "pid": "2580"
        },
        "registry": {
            "data": {
                "strings": "C:\\Scripts\\inventory.exe",
                "type": "REG_SZ"
            },
            "key": "HKEY_LOCAL_MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run",
            "value": "Inventory"
        },
        "user": {
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4657_registry_value_set_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4657",
            "id": 1316212,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A registry value was modified.",
        "message_summary": "A registry value was modified.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "HandleId": "0xd80",
                "NewValue": "C:\\Scripts\\inventory.exe",
                "NewValueType": "%%1873",
                "ObjectName": "\\REGISTRY\\MACHINE\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Run",
                "ObjectValueName": "Inventory",
                "OldValue": "-",
                "OldValueType": "-",
                "OperationType": "%%1904",
                "ProcessId": "0xa14",
                "ProcessName": "C:\\Windows\\regedit.exe",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316212,
            "task": "Registry",
            "task_raw": 12801,
            "version": 0
        }
    }
    ```



=== "windows_4663_file_deleted_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4663",
            "id": 1316209,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "An attempt was made to access an object.",
        "message_summary": "An attempt was made to access an object.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "AccessList": "%%1537\n\t\t\t\t",
                "AccessMask": "0x10000",
                "HandleId": "0x1fa4",
                "ObjectName": "C:\\Shares\\Finance\\report.xlsx",
                "ObjectServer": "Security",
                "ObjectType": "File",
                "ProcessId": "0xfb8",
                "ProcessName": "C:\\Windows\\explorer.exe",
                "ResourceAttributes": "S:AI",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316209,
            "task": "File System",
            "task_raw": 12800,
            "version": 1
        }
    }
    ```



=== "windows_4663_file_read"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "session": {
                "id": "0x501e3a"
            },
            "user": {
                "id": {
                    "type": "SID"
                },
                "sid": "S-1-2-3"
            }
        },
        "asim": {
            "event_type": "ObjectAccessed"
        },
        "event": {
            "action": "ObjectAccessed",
            "category": [
                "file"
            ],
            "code": "4663",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "FileEvent",
            "schema_version": "0.1.1",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "access"
            ]
        },
        "file": {
            "path": "C:\\Shares\\Finance\\report.xlsx"
        },
        "observer": {
            "hostname": "HOST1",
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "process": {
            "name": "C:\\Windows\\explorer.exe",
            "pid": "4024"
        },
        "target": {
            "file": {
                "path": {
                    "type": "Windows Local"
                }
            }
        },
        "user": {
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "type": "Regular",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4663_registry_key_read_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4663",
            "id": 1316211,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "An attempt was made to access an object.",
        "message_summary": "An attempt was made to access an object.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "AccessList": "%%4432\n\t\t\t\t",
                "AccessMask": "0x1",
                "HandleId": "0x3fc",
                "ObjectName": "\\REGISTRY\\MACHINE\\SOFTWARE\\Microsoft\\SystemCertificates\\MY\\Certificates",
                "ObjectServer": "Security",
                "ObjectType": "Key",
                "ProcessId": "0xfb8",
                "ProcessName": "C:\\Windows\\explorer.exe",
                "ResourceAttributes": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316211,
            "task": "Registry",
            "task_raw": 12801,
            "version": 1
        }
    }
    ```



=== "windows_4672_special_logon_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T05:38:16.4877871Z",
        "event": {
            "code": "4672",
            "id": 1311950,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": "0",
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "Special privileges assigned to new logon.\n\nSubject:\n\tSecurity ID:\t\tS-1-5-18\n\tAccount Name:\t\tSYSTEM\n\tAccount Domain:\t\tNT AUTHORITY\n\tLogon ID:\t\t0x3E7\n\nPrivileges:\t\tSeAssignPrimaryTokenPrivilege\n\t\t\tSeTcbPrivilege\n\t\t\tSeSecurityPrivilege\n\t\t\tSeTakeOwnershipPrivilege\n\t\t\tSeLoadDriverPrivilege\n\t\t\tSeBackupPrivilege\n\t\t\tSeRestorePrivilege\n\t\t\tSeDebugPrivilege\n\t\t\tSeAuditPrivilege\n\t\t\tSeSystemEnvironmentPrivilege\n\t\t\tSeImpersonatePrivilege\n\t\t\tSeDelegateSessionUserImpersonatePrivilege",
        "message_summary": "Special privileges assigned to new logon.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "PrivilegeList": "SeAssignPrimaryTokenPrivilege\n\t\t\tSeTcbPrivilege\n\t\t\tSeSecurityPrivilege\n\t\t\tSeTakeOwnershipPrivilege\n\t\t\tSeLoadDriverPrivilege\n\t\t\tSeBackupPrivilege\n\t\t\tSeRestorePrivilege\n\t\t\tSeDebugPrivilege\n\t\t\tSeAuditPrivilege\n\t\t\tSeSystemEnvironmentPrivilege\n\t\t\tSeImpersonatePrivilege\n\t\t\tSeDelegateSessionUserImpersonatePrivilege",
                "SubjectDomainName": "NT AUTHORITY",
                "SubjectLogonId": "0x3e7",
                "SubjectUserName": "SYSTEM",
                "SubjectUserSid": "S-1-5-18"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1311950,
            "task": "Special Logon",
            "task_raw": 12548
        }
    }
    ```



=== "windows_4688_process_creation"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "actor": {
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "ProcessCreated"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "ACME\\User2"
            }
        },
        "event": {
            "action": "ProcessCreated",
            "category": [
                "process"
            ],
            "code": "4688",
            "count": 1,
            "end": "2025-06-16T18:34:48.9666411Z",
            "kind": "event",
            "outcome": "success",
            "schema": "ProcessEvent",
            "schema_version": "0.1.3",
            "start": "2025-06-16T18:34:48.9666411Z",
            "type": [
                "start"
            ]
        },
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "process": {
            "name": "C:\\Windows\\System32\\svchost.exe",
            "pid": "868"
        },
        "target": {
            "process": {
                "id": "5204",
                "name": "C:\\Windows\\System32\\dllhost.exe",
                "token": {
                    "elevation": "%%1936"
                }
            },
            "user": {
                "id": {
                    "type": "SID"
                },
                "session": {
                    "id": "0xa30975"
                }
            },
            "username": {
                "type": "Windows"
            }
        },
        "user": {
            "id": "S-1-5-18",
            "name": "ACME\\UserName01$",
            "type": "Machine",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4688_process_creation_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "event": {
            "code": "4688",
            "id": 1316146,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 4,
            "thread_id": 496
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A new process has been created.\n\nCreator Subject:\n\tSecurity ID:\t\tS-1-5-18\n\tAccount Name:\t\tUserName01$\n\tAccount Domain:\t\tACME\n\tLogon ID:\t\t0x3E7\n\nTarget Subject:\n\tSecurity ID:\t\tS-1-2-3-4\n\tAccount Name:\t\tUser2\n\tAccount Domain:\t\tHOST1\n\tLogon ID:\t\t0xA30975\n\nProcess Information:\n\tNew Process ID:\t\t0x1454\n\tNew Process Name:\tC:\\Windows\\System32\\dllhost.exe\n\tToken Elevation Type:\tTokenElevationTypeDefault (1)\n\tMandatory Label:\t\tS-1-16-12288\n\tCreator Process ID:\t0x364\n\tCreator Process Name:\tC:\\Windows\\System32\\svchost.exe\n\tProcess Command Line:\t\n\nToken Elevation Type indicates the type of token that was assigned to the new process in accordance with User Account Control policy.\n\nType 1 is a full token with no privileges removed or groups disabled.  A full token is only used if User Account Control is disabled or if the user is the built-in Administrator account or a service account.\n\nType 2 is an elevated token with no privileges removed or groups disabled.  An elevated token is used when User Account Control is enabled and the user chooses to start the program using Run as administrator.  An elevated token is also used when an application is configured to always require administrative privilege or to always require maximum privilege, and the user is a member of the Administrators group.\n\nType 3 is a limited token with administrative privileges removed and administrative groups disabled.  The limited token is used when User Account Control is enabled, the application does not require administrative privilege, and the user does not choose to start the program using Run as administrator.",
        "message_summary": "A new process has been created.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "MandatoryLabel": "S-1-16-12288",
                "NewProcessId": "0x1454",
                "NewProcessName": "C:\\Windows\\System32\\dllhost.exe",
                "ParentProcessName": "C:\\Windows\\System32\\svchost.exe",
                "ProcessId": "0x364",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x3e7",
                "SubjectUserName": "UserName01$",
                "SubjectUserSid": "S-1-5-18",
                "TargetDomainName": "HOST1",
                "TargetLogonId": "0xa30975",
                "TargetUserName": "User2",
                "TargetUserSid": "S-1-2-3-4",
                "TokenElevationType": "%%1936"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316146,
            "task": "Process Creation",
            "task_raw": 13312,
            "version": 2
        }
    }
    ```



=== "windows_4688_process_creation_no_target_account"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "ProcessCreated"
        },
        "destination": {
            "user": {
                "id": "S-1-0-0",
                "name": "Nobody"
            }
        },
        "event": {
            "action": "ProcessCreated",
            "category": [
                "process"
            ],
            "code": "4688",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "ProcessEvent",
            "schema_version": "0.1.3",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "start"
            ]
        },
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "process": {
            "name": "C:\\Windows\\System32\\svchost.exe",
            "pid": "868"
        },
        "target": {
            "process": {
                "id": "5204",
                "name": "C:\\Windows\\System32\\dllhost.exe",
                "token": {
                    "elevation": "%%1936"
                }
            },
            "user": {
                "id": {
                    "type": "SID"
                },
                "session": {
                    "id": "0x0"
                }
            },
            "username": {
                "type": "Simple"
            }
        },
        "user": {
            "id": "S-1-5-18",
            "name": "ACME\\UserName1$",
            "type": "Machine",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4688_process_creation_no_target_domain"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "ProcessCreated"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "-\\User2"
            }
        },
        "event": {
            "action": "ProcessCreated",
            "category": [
                "process"
            ],
            "code": "4688",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "ProcessEvent",
            "schema_version": "0.1.3",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "start"
            ]
        },
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "process": {
            "name": "C:\\Windows\\System32\\svchost.exe",
            "pid": "868"
        },
        "target": {
            "process": {
                "id": "5204",
                "name": "C:\\Windows\\System32\\dllhost.exe",
                "token": {
                    "elevation": "%%1936"
                }
            },
            "user": {
                "id": {
                    "type": "SID"
                },
                "session": {
                    "id": "0xa30975"
                }
            }
        },
        "user": {
            "id": "S-1-5-18",
            "name": "ACME\\UserName1$",
            "type": "Machine",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4698_scheduled_task_created"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "acting": {
            "app": {
                "id": "2580",
                "type": "Process"
            }
        },
        "actor": {
            "session": {
                "id": "5250618"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "Create"
        },
        "event": {
            "action": "Create",
            "category": [
                "configuration"
            ],
            "code": "4698",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "AuditEvent",
            "schema_version": "0.1.0",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "creation"
            ]
        },
        "new": {
            "value": "<?xml version=\"1.0\" encoding=\"UTF-16\"?><Task version=\"1.2\" xmlns=\"http://schemas.microsoft.com/windows/2004/02/mit/task\"><RegistrationInfo><Author>ACME\\User1</Author><URI>\\Example\\Inventory</URI></RegistrationInfo><Actions Context=\"Author\"><Exec><Command>C:\\Scripts\\inventory.exe</Command></Exec></Actions></Task>"
        },
        "object": {
            "name": "\\Example\\Inventory",
            "type": "Scheduled Task"
        },
        "observer": {
            "hostname": "HOST1",
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "operation": "Create Scheduled Task",
        "user": {
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4698_scheduled_task_created_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4698",
            "id": 1316216,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A scheduled task was created.",
        "message_summary": "A scheduled task was created.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "ClientProcessId": "2580",
                "ClientProcessStartKey": "3096224743868699",
                "FQDN": "HOST1",
                "ParentProcessId": "4024",
                "RpcCallClientLocality": "0",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TaskContent": "<?xml version=\"1.0\" encoding=\"UTF-16\"?><Task version=\"1.2\" xmlns=\"http://schemas.microsoft.com/windows/2004/02/mit/task\"><RegistrationInfo><Author>ACME\\User1</Author><URI>\\Example\\Inventory</URI></RegistrationInfo><Actions Context=\"Author\"><Exec><Command>C:\\Scripts\\inventory.exe</Command></Exec></Actions></Task>",
                "TaskName": "\\Example\\Inventory"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316216,
            "task": "Other Object Access Events",
            "task_raw": 12804,
            "version": 1
        }
    }
    ```



=== "windows_4698_scheduled_task_created_user_group"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "acting": {
            "app": {
                "id": "2580",
                "type": "Process"
            }
        },
        "actor": {
            "session": {
                "id": "5250618"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "Create"
        },
        "event": {
            "action": "Create",
            "category": [
                "configuration"
            ],
            "code": "4698",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "AuditEvent",
            "schema_version": "0.1.0",
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "creation"
            ]
        },
        "new": {
            "value": "<?xml version=\"1.0\" encoding=\"UTF-16\"?><Task version=\"1.2\" xmlns=\"http://schemas.microsoft.com/windows/2004/02/mit/task\"><RegistrationInfo><Author>ACME\\User1</Author><URI>\\Example\\Inventory</URI></RegistrationInfo><Actions Context=\"Author\"><Exec><Command>C:\\Scripts\\inventory.exe</Command></Exec></Actions></Task>"
        },
        "object": {
            "name": "\\Example\\Inventory",
            "type": "Scheduled Task"
        },
        "observer": {
            "hostname": "HOST1",
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "operation": "Create Scheduled Task",
        "user": {
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "user_type": "Windows",
            "group": {
                "id": "S-1-2-3-4",
                "name": "Admin"
            }
        }
    }
    ```



=== "windows_4702_scheduled_task_updated_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4702",
            "id": 1316218,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A scheduled task was updated.",
        "message_summary": "A scheduled task was updated.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "ClientProcessId": "2580",
                "ClientProcessStartKey": "3096224743868699",
                "FQDN": "HOST1",
                "ParentProcessId": "4024",
                "RpcCallClientLocality": "0",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TaskContentNew": "<?xml version=\"1.0\" encoding=\"UTF-16\"?><Task version=\"1.2\" xmlns=\"http://schemas.microsoft.com/windows/2004/02/mit/task\"><RegistrationInfo><Author>ACME\\User1</Author><URI>\\Example\\Inventory</URI></RegistrationInfo><Actions Context=\"Author\"><Exec><Command>C:\\Scripts\\inventory.exe</Command><Arguments>--full</Arguments></Exec></Actions></Task>",
                "TaskName": "\\Example\\Inventory"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316218,
            "task": "Other Object Access Events",
            "task_raw": 12804,
            "version": 1
        }
    }
    ```



=== "windows_4720_user_created"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "original": {
                "user": {
                    "type": "User"
                }
            },
            "session": {
                "id": "0x501e3a"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "UserCreated",
            "event_type": "UserCreated"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "HOST1\\User2",
                "roles": "Other"
            }
        },
        "event": {
            "action": "UserCreated",
            "category": [
                "iam"
            ],
            "code": "4720",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "UserManagement",
            "schema_version": "0.1.1",
            "severity": 0,
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "user",
                "creation"
            ]
        },
        "log": {
            "level": "informational"
        },
        "message": "4720 - A user account was created.",
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "target": {
            "user": {
                "id": {
                    "type": "SID"
                }
            },
            "username": {
                "type": "Windows"
            }
        },
        "user": {
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "type": "Other",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4720_user_created_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4720",
            "id": 1316201,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A user account was created.",
        "message_summary": "A user account was created.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "AccountExpires": "%%1794",
                "AllowedToDelegateTo": "-",
                "DisplayName": "%%1793",
                "HomeDirectory": "%%1793",
                "HomePath": "%%1793",
                "LogonHours": "%%1797",
                "NewUacValue": "0x15",
                "OldUacValue": "0x0",
                "PasswordLastSet": "%%1794",
                "PrimaryGroupId": "513",
                "PrivilegeList": "-",
                "ProfilePath": "%%1793",
                "SamAccountName": "User2",
                "ScriptPath": "%%1793",
                "SidHistory": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "HOST1",
                "TargetSid": "S-1-2-3-4",
                "TargetUserName": "User2",
                "UserAccountControl": "\n\t\t%%2080\n\t\t%%2082\n\t\t%%2084",
                "UserParameters": "%%1793",
                "UserPrincipalName": "-",
                "UserWorkstations": "%%1793"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316201,
            "task": "User Account Management",
            "task_raw": 13824,
            "version": 0
        }
    }
    ```



=== "windows_4726_user_deleted_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4726",
            "id": 1316202,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A user account was deleted.",
        "message_summary": "A user account was deleted.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "PrivilegeList": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "HOST1",
                "TargetSid": "S-1-2-3-4",
                "TargetUserName": "User2"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316202,
            "task": "User Account Management",
            "task_raw": 13824,
            "version": 0
        }
    }
    ```



=== "windows_4728_group_member_added"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "original": {
                "user": {
                    "type": "User"
                }
            },
            "session": {
                "id": "0x501e3a"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "GroupModified",
            "event_type": "UserAddedToGroup"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "CN=User2,CN=Users,DC=example,DC=com",
                "roles": "Other"
            }
        },
        "event": {
            "action": "UserAddedToGroup",
            "category": [
                "iam"
            ],
            "code": "4728",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "UserManagement",
            "schema_version": "0.1.1",
            "severity": 0,
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "group",
                "change"
            ]
        },
        "group": {
            "id": {
                "type": "SID"
            },
            "name": {
                "type": "Windows"
            },
            "type": "Global Security Enabled"
        },
        "log": {
            "level": "informational"
        },
        "message": "4728 - A member was added to a security-enabled global group.",
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "target": {
            "username": {
                "type": "DN"
            }
        },
        "user": {
            "group": {
                "id": "S-1-5-21-1111111111-2222222222-3333333333-512",
                "name": "ACME\\Admin"
            },
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "type": "Other",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4728_group_member_added_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T05:38:16.4877871Z",
        "event": {
            "code": "4728",
            "id": 1311950,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": "0",
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A member was added to a security-enabled global group.",
        "message_summary": "A member was added to a security-enabled global group.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "MemberName": "CN=User2,CN=Users,DC=example,DC=com",
                "MemberSid": "S-1-2-3-4",
                "PrivilegeList": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "ACME",
                "TargetSid": "S-1-5-21-1111111111-2222222222-3333333333-512",
                "TargetUserName": "Admin"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1311950,
            "task": "Security Group Management",
            "task_raw": 12548
        }
    }
    ```



=== "windows_4732_group_member_added"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "original": {
                "user": {
                    "type": "User"
                }
            },
            "session": {
                "id": "0x501e3a"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "GroupModified",
            "event_type": "UserAddedToGroup"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "-",
                "roles": "Other"
            }
        },
        "event": {
            "action": "UserAddedToGroup",
            "category": [
                "iam"
            ],
            "code": "4732",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "UserManagement",
            "schema_version": "0.1.1",
            "severity": 0,
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "group",
                "change"
            ]
        },
        "group": {
            "id": {
                "type": "SID"
            },
            "name": {
                "type": "Windows"
            },
            "type": "Local Security Enabled"
        },
        "log": {
            "level": "informational"
        },
        "message": "4732 - A member was added to a security-enabled local group.",
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "target": {
            "username": {
                "type": "Simple"
            }
        },
        "user": {
            "group": {
                "id": "S-1-5-21-1111111111-2222222222-3333333333-1001",
                "name": "HOST1\\Admin"
            },
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "type": "Other",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4732_group_member_added_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4732",
            "id": 1316204,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A member was added to a security-enabled local group.",
        "message_summary": "A member was added to a security-enabled local group.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "MemberName": "-",
                "MemberSid": "S-1-2-3-4",
                "PrivilegeList": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "HOST1",
                "TargetSid": "S-1-5-21-1111111111-2222222222-3333333333-1001",
                "TargetUserName": "Admin"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316204,
            "task": "Security Group Management",
            "task_raw": 13826,
            "version": 0
        }
    }
    ```



=== "windows_4740_account_locked_out"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "original": {
                "user": {
                    "type": "Machine"
                }
            },
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "UserModified",
            "event_type": "UserLocked"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "HOST2\\User2",
                "roles": "Other"
            }
        },
        "event": {
            "action": "UserLocked",
            "category": [
                "iam"
            ],
            "code": "4740",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "UserManagement",
            "schema_version": "0.1.1",
            "severity": 0,
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "user",
                "change"
            ]
        },
        "log": {
            "level": "informational"
        },
        "message": "4740 - A user account was locked out.",
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "target": {
            "user": {
                "id": {
                    "type": "SID"
                }
            },
            "username": {
                "type": "Windows"
            }
        },
        "user": {
            "id": "S-1-5-18",
            "name": "ACME\\UserName1$",
            "type": "Machine",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4740_account_locked_out_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4740",
            "id": 1316203,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A user account was locked out.",
        "message_summary": "A user account was locked out.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x3e7",
                "SubjectUserName": "UserName1$",
                "SubjectUserSid": "S-1-5-18",
                "TargetDomainName": "HOST2",
                "TargetSid": "S-1-2-3-4",
                "TargetUserName": "User2"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316203,
            "task": "User Account Management",
            "task_raw": 13824,
            "version": 0
        }
    }
    ```



=== "windows_4744_distribution_group_created"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "actor": {
            "session": {
                "id": "0x501e3a"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_sub_type": "GroupCreated",
            "event_type": "GroupCreated"
        },
        "event": {
            "action": "GroupCreated",
            "category": [
                "iam"
            ],
            "code": "4744",
            "count": 1,
            "end": "2025-06-16T18:40:12.1234567Z",
            "kind": "event",
            "outcome": "success",
            "schema": "UserManagement",
            "schema_version": "0.1.1",
            "severity": 0,
            "start": "2025-06-16T18:40:12.1234567Z",
            "type": [
                "group",
                "creation"
            ]
        },
        "group": {
            "id": {
                "type": "SID"
            },
            "name": {
                "type": "Windows"
            },
            "type": "Local Distribution"
        },
        "log": {
            "level": "informational"
        },
        "message": "4744 - A security-disabled local group was created.",
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Security Events",
            "vendor": "Microsoft"
        },
        "user": {
            "group": {
                "id": "S-1-5-21-1111111111-2222222222-3333333333-1191",
                "name": "ACME\\Admin"
            },
            "id": "S-1-2-3",
            "name": "ACME\\User1",
            "type": "Other",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_4759_distribution_group_created_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4759",
            "id": 1316206,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A security-disabled universal group was created.",
        "message_summary": "A security-disabled universal group was created.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "PrivilegeList": "-",
                "SamAccountName": "Service",
                "SidHistory": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "ACME",
                "TargetSid": "S-1-5-21-1111111111-2222222222-3333333333-1190",
                "TargetUserName": "Service"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316206,
            "task": "Distribution Group Management",
            "task_raw": 13827,
            "version": 0
        }
    }
    ```



=== "windows_4761_distribution_group_member_added_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "4761",
            "id": 1316207,
            "kind": "event",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A member was added to a security-disabled universal group.",
        "message_summary": "A member was added to a security-disabled universal group.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "MemberName": "CN=User2,CN=Users,DC=example,DC=com",
                "MemberSid": "S-1-2-3-4",
                "PrivilegeList": "-",
                "SubjectDomainName": "ACME",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "ACME",
                "TargetSid": "S-1-5-21-1111111111-2222222222-3333333333-1190",
                "TargetUserName": "Service"
            },
            "keywords": "Audit Success",
            "keywords_raw": "0x8020000000000000",
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1316207,
            "task": "Distribution Group Management",
            "task_raw": 13827,
            "version": 0
        }
    }
    ```



=== "windows_4798_group_membership_enumerated_all_route"


    ```json
	{
        "@timestamp": "2025-06-04T12:03:13.3809017Z",
        "event": {
            "code": "4798",
            "id": 1070942,
            "kind": "event",
            "original": "<Record>\n  <API></API>\n  <XML></XML>\n  <System>\n    <TimeCreated>\n      <SystemTime>2025-06-04T12:03:13.3809017Z</SystemTime>\n    </TimeCreated>\n    <Provider Name=\"Microsoft-Windows-Security-Auditing\" Guid=\"{54849625-5478-4994-a5ba-3e3b0328c30d}\" EventSourceName=\"\"></Provider>\n    <Correlation ActivityID=\"{2f02159b-d51f-0002-3016-022f1fd5db01}\" RelatedActivityID=\"\"></Correlation>\n  </System>\n  <RenderingInfo>\n    <Opcode>Info</Opcode>\n    <Task>User Account Management</Task>\n    <Level>Information</Level>\n    <Message>A user&#39;s local group membership was enumerated.&#xA;&#xA;Subject:&#xA;&#x9;Security ID:&#x9;&#x9;S-1-2-3&#xA;&#x9;Account Name:&#x9;&#x9;User1&#xA;&#x9;Account Domain:&#x9;&#x9;HOST1&#xA;&#x9;Logon ID:&#x9;&#x9;0x501E3A&#xA;&#xA;User:&#xA;&#x9;Security ID:&#x9;&#x9;S-1-2-3&#xA;&#x9;Account Name:&#x9;&#x9;User1&#xA;&#x9;Account Domain:&#x9;&#x9;HOST1&#xA;&#xA;Process Information:&#xA;&#x9;Process ID:&#x9;&#x9;0xae8&#xA;&#x9;Process Name:&#x9;&#x9;C:\\Program Files\\Git\\usr\\bin\\sh.exe</Message>\n  </RenderingInfo>\n  <ProcessingErrorData>\n    <DataItemName></DataItemName>\n  </ProcessingErrorData>\n  <System>\n    <Channel>Security</Channel>\n    <Computer>HOST1</Computer>\n  </System>\n  <RenderErr></RenderErr>\n  <System>\n    <Security UserID=\"\">\n      <Name></Name>\n      <Domain></Domain>\n      <Type>0</Type>\n    </Security>\n  </System>\n  <UserData>\n    <Name></Name>\n  </UserData>\n  <EventData>\n    <Pairs>\n      <Key>TargetUserName</Key>\n      <Value>User1</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetDomainName</Key>\n      <Value>HOST1</Value>\n    </Pairs>\n    <Pairs>\n      <Key>TargetSid</Key>\n      <Value>S-1-2-3</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectUserSid</Key>\n      <Value>S-1-2-3</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectUserName</Key>\n      <Value>User1</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectDomainName</Key>\n      <Value>HOST1</Value>\n    </Pairs>\n    <Pairs>\n      <Key>SubjectLogonId</Key>\n      <Value>0x501e3a</Value>\n    </Pairs>\n    <Pairs>\n      <Key>CallerProcessId</Key>\n      <Value>0xae8</Value>\n    </Pairs>\n    <Pairs>\n      <Key>CallerProcessName</Key>\n      <Value>C:\\Program Files\\Git\\usr\\bin\\sh.exe</Value>\n    </Pairs>\n  </EventData>\n  <RenderingInfo>\n    <Keywords>\n      <Keyword>Audit Success</Keyword>\n    </Keywords>\n  </RenderingInfo>\n  <System>\n    <EventRecordID>1070942</EventRecordID>\n    <Keywords>9232379236109516800</Keywords>\n    <Execution ProcessID=\"944\" ThreadID=\"9856\" ProcessorID=\"0\" SessionID=\"0\" KernelTime=\"0\" UserTime=\"0\" ProcessorTime=\"0\"></Execution>\n    <EventID Qualifiers=\"0\">4798</EventID>\n  </System>\n  <ProcessingErrorData>\n    <ErrorCode>0</ErrorCode>\n  </ProcessingErrorData>\n  <System>\n    <Task>13824</Task>\n    <Level>0</Level>\n    <Version>0</Version>\n    <Opcode>0</Opcode>\n  </System>\n</Record>",
            "outcome": "success",
            "provider": "Microsoft-Windows-Security-Auditing"
        },
        "execution": {
            "process_id": 944,
            "thread_id": 9856
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Error",
            "level_raw": 2,
            "source": "Microsoft-Windows-Security-Auditing"
        },
        "message": "A user's local group membership was enumerated.",
        "message_details": "{\"Process Information\":{\"Process ID\":\"0xae8\",\"Process Name\":\"C:\\\\Program Files\\\\Git\\\\usr\\\\bin\\\\sh.exe\"},\"Subject\":{\"Account Domain\":\"HOST1\",\"Account Name\":\"User1\",\"Logon ID\":\"0x501E3A\",\"Security ID\":\"S-1-2-3\"},\"User\":{\"Account Domain\":\"HOST1\",\"Account Name\":\"User1\",\"Security ID\":\"S-1-2-3\"}}",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Security",
            "event_data": {
                "CallerProcessId": "0xae8",
                "CallerProcessName": "C:\\Program Files\\Git\\usr\\bin\\sh.exe",
                "SubjectDomainName": "HOST1",
                "SubjectLogonId": "0x501e3a",
                "SubjectUserName": "User1",
                "SubjectUserSid": "S-1-2-3",
                "TargetDomainName": "HOST1",
                "TargetSid": "S-1-2-3",
                "TargetUserName": "User1"
            },
            "event_data_xml": "<EventData>\n  <Data Name=\"CallerProcessId\">0xae8</Data>\n  <Data Name=\"CallerProcessName\">C:\\Program Files\\Git\\usr\\bin\\sh.exe</Data>\n  <Data Name=\"SubjectDomainName\">HOST1</Data>\n  <Data Name=\"SubjectLogonId\">0x501e3a</Data>\n  <Data Name=\"SubjectUserName\">User1</Data>\n  <Data Name=\"SubjectUserSid\">S-1-2-3</Data>\n  <Data Name=\"TargetDomainName\">HOST1</Data>\n  <Data Name=\"TargetSid\">S-1-2-3</Data>\n  <Data Name=\"TargetUserName\">User1</Data>\n</EventData>",
            "keywords": "Audit Success",
            "opcode": "Info",
            "provider_guid": "{54849625-5478-4994-a5ba-3e3b0328c30d}",
            "provider_name": "Microsoft-Windows-Security-Auditing",
            "record_id": 1070942,
            "task": "User Account Management",
            "task_raw": 11
        }
    }
    ```



=== "windows_7045_service_installed_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:40:12.1234567Z",
        "event": {
            "code": "7045",
            "id": 38955,
            "kind": "event",
            "provider": "Service Control Manager"
        },
        "execution": {
            "process_id": 768,
            "thread_id": 7568
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 4,
            "source": "Service Control Manager"
        },
        "message": "A service was installed in the system.",
        "message_summary": "A service was installed in the system.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {
            "domain": "ACME",
            "full_name": "ACME\\User1",
            "id": "S-1-2-3",
            "name": "User1",
            "type": "User"
        },
        "winlog": {
            "channel": "System",
            "event_data": {
                "AccountName": "LocalSystem",
                "ImagePath": "\"C:\\Program Files\\Example\\agent.exe\" --service",
                "ServiceName": "ExampleAgent",
                "ServiceType": "user mode service",
                "StartType": "auto start"
            },
            "keywords": "Classic",
            "keywords_raw": "0x8080000000000000",
            "opcode_raw": 0,
            "provider_guid": "{555908d1-a6d7-4695-8e1e-26931d2012f4}",
            "provider_name": "Service Control Manager",
            "record_id": 38955,
            "task_raw": 0,
            "version": 0
        }
    }
    ```



=== "windows_8002_applocker_allowed_all_route"


    ```json
	{
        "@timestamp": "2025-06-04T12:55:22.0652364Z",
        "event": {
            "code": "8002",
            "id": 431122,
            "kind": "event",
            "provider": "Microsoft-Windows-AppLocker"
        },
        "execution": {
            "process_id": 13792,
            "thread_id": 9892
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-AppLocker"
        },
        "message": "%PROGRAMFILES%\\EXAMPLE\\INVENTORY.EXE was allowed to run.",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {
            "domain": "ACME",
            "full_name": "ACME\\User1",
            "id": "S-1-2-3",
            "name": "User1",
            "type": "User"
        },
        "winlog": {
            "channel": "Microsoft-Windows-AppLocker/EXE and DLL",
            "opcode": "Info",
            "provider_guid": "{cbda4dbf-8d5d-4f69-9578-be14aa540d22}",
            "provider_name": "Microsoft-Windows-AppLocker",
            "record_id": 431122,
            "user_data": {
                "FileHash": "50D858E0985ECC7F60418AAF0CC5AB587F42C2570A884095A9E8CCACD0F6545C",
                "FileHashLength": "32",
                "FilePath": "%PROGRAMFILES%\\EXAMPLE\\INVENTORY.EXE",
                "FilePathLength": "36",
                "Fqbn": "-",
                "FqbnLength": "1",
                "FullFilePath": "C:\\Program Files\\Example\\inventory.exe",
                "FullFilePathLength": "38",
                "PolicyName": "EXE",
                "PolicyNameLength": "3",
                "RuleId": "{921cc481-6e17-4653-8f75-050b80acca20}",
                "RuleName": "(Default Rule) All files located in the Program Files folder",
                "RuleNameLength": "60",
                "RuleSddl": "D:(XA;;FX;;;S-1-1-0;(APPID://PATH Contains \"%PROGRAMFILES%\\*\"))",
                "RuleSddlLength": "63",
                "TargetLogonId": "0x501e3a",
                "TargetProcessId": "12412",
                "TargetUser": "S-1-2-3"
            }
        }
    }
    ```



=== "windows_dns_query"


    ```json
	{
        "@timestamp": "2025-10-06T07:44:04Z",
        "asim": {
            "event_sub_type": "request",
            "event_type": "Query"
        },
        "dns": {
            "flags": {
                "authenticated": false,
                "authoritative": false,
                "checking": {
                    "disabled": false
                },
                "recursion": {
                    "available": false,
                    "desired": true
                },
                "truncated": false,
                "z": false
            },
            "header_flags": "0100",
            "id": "4bff",
            "query": {
                "class": 1,
                "type": 1
            },
            "question": {
                "class": "IN",
                "name": "update.example.com",
                "type": "A"
            },
            "response": {
                "code": 0
            }
        },
        "event": {
            "action": "Query",
            "category": [
                "network"
            ],
            "code": "257",
            "count": 1,
            "end": "2025-10-06T07:44:04Z",
            "kind": "event",
            "original_uid": "257",
            "outcome": "success",
            "reason": "NOERROR",
            "schema_version": "0.1.7",
            "severity": 0,
            "start": "2025-10-06T07:44:04Z",
            "type": [
                "protocol"
            ]
        },
        "log": {
            "level": "informational"
        },
        "network": {
            "protocol": "dns",
            "transport": "udp",
            "type": "ipv4"
        },
        "observer": {
            "hostname": "HOST3",
            "ip": "192.168.1.16",
            "name": "HOST3",
            "os": {
                "name": "Windows"
            },
            "product": "DNS Server",
            "vendor": "Microsoft",
            "version": "Windows-DNS-Log"
        },
        "source": {
            "ip": "127.0.0.1",
            "port": 50864
        },
        "transaction": {
            "id": {
                "hex": "4bff"
            }
        }
    }
    ```



=== "windows_dns_query_all_route"


    ```json
	{
        "@timestamp": "2025-10-06T07:44:04Z",
        "event": {
            "id": 257,
            "kind": "file",
            "provider": "Windows-DNS-Log"
        },
        "execution": {},
        "host": {
            "ip_address": "192.168.1.16",
            "name": "HOST3"
        },
        "log": {},
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "event_data": {
                "AA": "false",
                "AD": "false",
                "CD": "false",
                "DnsResponseCodeName": "NOERROR",
                "EventCode": "257",
                "EventDescription": "Recursive DNS query received",
                "EventResult": "Success",
                "EventResultDetails": "0",
                "QCLASS": "1",
                "QTYPE": "A",
                "QueryClassName": "IN",
                "QueryType": "1",
                "RA": "false",
                "RCODE": "0",
                "RD": "true",
                "TC": "false",
                "Z": "false",
                "context": "PACKET",
                "date": "10/6/2025",
                "event_id": "257",
                "flags": "0100",
                "flags_char": "D",
                "flags_hex": "0001",
                "internal_packet_id": "000001FD48954D80",
                "network_direction": "ingress",
                "network_transport": "udp",
                "opcode": "QUERY",
                "opcode_raw": "Q",
                "outcome": "success",
                "qname_wire": "(6)update(7)example(3)com(0)",
                "qtype_raw": "A",
                "question_class": "IN",
                "question_name": "update.example.com",
                "question_type": "A",
                "response_code": "NOERROR",
                "source_ip": "127.0.0.1",
                "source_port": "50864",
                "thread_id": "11B0",
                "time": "12:44:04 AM",
                "type": "query",
                "xid_hex": "4bff"
            }
        }
    }
    ```



=== "windows_sysmon_10_process_access_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "event": {
            "code": "10",
            "id": 1316146,
            "kind": "event",
            "provider": "Microsoft-Windows-Sysmon"
        },
        "execution": {
            "process_id": 4,
            "thread_id": 496
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Sysmon"
        },
        "message": "Process accessed:",
        "message_summary": "Process accessed:",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Microsoft-Windows-Sysmon/Operational",
            "event_data": {
                "CallTrace": "C:\\Windows\\SYSTEM32\\ntdll.dll+9d4c4|C:\\Windows\\System32\\KERNELBASE.dll+2c13e",
                "GrantedAccess": "0x1010",
                "RuleName": "-",
                "SourceImage": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
                "SourceProcessGUID": "{00000000-0000-0000-0000-000000000002}",
                "SourceProcessId": "5204",
                "SourceThreadId": "6120",
                "SourceUser": "ACME\\User1",
                "TargetImage": "C:\\Windows\\system32\\lsass.exe",
                "TargetProcessGUID": "{00000000-0000-0000-0000-000000000004}",
                "TargetProcessId": "712",
                "TargetUser": "NT AUTHORITY\\SYSTEM",
                "UtcTime": "2025-06-16 18:34:48.966"
            },
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{5770385f-c22a-43e0-bf4c-06f5698ffbd9}",
            "provider_name": "Microsoft-Windows-Sysmon",
            "record_id": 1316146,
            "task": "Process accessed (rule: ProcessAccess)",
            "task_raw": 10,
            "version": 3
        }
    }
    ```



=== "windows_sysmon_1_process_creation"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "actor": {
            "session": {
                "id": "0x3e7"
            },
            "user": {
                "id": {
                    "type": "SID"
                }
            }
        },
        "asim": {
            "event_type": "ProcessCreated"
        },
        "destination": {
            "user": {
                "id": "S-1-2-3-4",
                "name": "ACME\\User2"
            }
        },
        "event": {
            "action": "ProcessCreated",
            "category": [
                "process"
            ],
            "code": "1",
            "count": 1,
            "end": "2025-06-16T18:34:48.9666411Z",
            "kind": "event",
            "outcome": "success",
            "schema": "ProcessEvent",
            "schema_version": "0.1.3",
            "start": "2025-06-16T18:34:48.9666411Z",
            "type": [
                "start"
            ]
        },
        "observer": {
            "hostname": "HOST1",
            "os": {
                "name": "Windows"
            },
            "product": "Sysmon",
            "vendor": "Microsoft"
        },
        "process": {
            "args": "C:\\Windows\\system32\\services.exe",
            "name": "C:\\Windows\\System32\\services.exe",
            "pid": "488"
        },
        "target": {
            "process": {
                "command": {
                    "line": "powershell.exe -NoProfile -File C:\\Scripts\\inventory.ps1"
                },
                "current": {
                    "directory": "C:\\Windows\\system32\\"
                },
                "guid": "{00000000-0000-0000-0000-000000000005}",
                "id": "4860",
                "integrity": {
                    "level": "System"
                },
                "m": {
                    "d5": "0123456789ABCDEF0123456789ABCDEF"
                },
                "name": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
                "s": {
                    "h": {
                        "a1": "0123456789ABCDEF0123456789ABCDEF01234567",
                        "a256": "0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF"
                    }
                }
            },
            "user": {
                "id": {
                    "type": "SID"
                },
                "session": {
                    "id": "0xa30975"
                }
            },
            "username": {
                "type": "Windows"
            }
        },
        "user": {
            "id": "S-1-5-18",
            "name": "ACME\\UserName01$",
            "type": "Machine",
            "user_type": "Windows"
        }
    }
    ```



=== "windows_sysmon_1_process_creation_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "event": {
            "code": "1",
            "id": 1316146,
            "kind": "event",
            "provider": "Microsoft-Windows-Sysmon"
        },
        "execution": {
            "process_id": 4,
            "thread_id": 496
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Sysmon"
        },
        "message": "Process Create:",
        "message_summary": "Process Create:",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Microsoft-Windows-Sysmon/Operational",
            "event_data": {
                "CommandLine": "cmd.exe /c whoami",
                "CurrentDirectory": "C:\\Windows\\System32\\",
                "Image": "C:\\Windows\\System32\\cmd.exe",
                "IntegrityLevel": "High",
                "LogonId": "0x3e7",
                "OriginalFileName": "Cmd.Exe",
                "ParentCommandLine": "C:\\Windows\\system32\\svchost.exe -k netsvcs -p",
                "ParentImage": "C:\\Windows\\System32\\svchost.exe",
                "ParentProcessGuid": "{00000000-0000-0000-0000-000000000001}",
                "ParentProcessId": "868",
                "ParentUser": "NT AUTHORITY\\SYSTEM",
                "ProcessGuid": "{00000000-0000-0000-0000-000000000002}",
                "ProcessId": "5204",
                "RuleName": "-",
                "User": "ACME\\User1",
                "UtcTime": "2025-06-16 18:34:48.966",
                "Hashes": "SHA1=ADC83B19E793491B1C6EA0FD8B46CD9F32E592FC,MD5=68B329DA9893E34099C7D8AD5CB9C940,SHA256=01BA4719C80B6FE911B091A7C05124B64EEECE964E09C058EF8F9805DACA546B,IMPHASH=00000000000000000000000000000000"
            },
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{5770385f-c22a-43e0-bf4c-06f5698ffbd9}",
            "provider_name": "Microsoft-Windows-Sysmon",
            "record_id": 1316146,
            "task": "Process Create (rule: ProcessCreate)",
            "task_raw": 1,
            "version": 2
        }
    }
    ```



=== "windows_sysmon_22_dns_query_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "event": {
            "code": "22",
            "id": 1316146,
            "kind": "event",
            "provider": "Microsoft-Windows-Sysmon"
        },
        "execution": {
            "process_id": 4,
            "thread_id": 496
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Sysmon"
        },
        "message": "Dns query:",
        "message_summary": "Dns query:",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Microsoft-Windows-Sysmon/Operational",
            "event_data": {
                "Image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
                "ProcessGuid": "{00000000-0000-0000-0000-000000000002}",
                "ProcessId": "5204",
                "QueryName": "update.example.com",
                "QueryResults": "type:  5 edge.example.com;::ffff:203.0.113.35;2001:db8::35;",
                "QueryStatus": "0",
                "RuleName": "-",
                "User": "ACME\\User1",
                "UtcTime": "2025-06-16 18:34:48.966"
            },
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{5770385f-c22a-43e0-bf4c-06f5698ffbd9}",
            "provider_name": "Microsoft-Windows-Sysmon",
            "record_id": 1316146,
            "task": "Dns query (rule: DnsQuery)",
            "task_raw": 22,
            "version": 5
        }
    }
    ```



=== "windows_sysmon_3_network_connection_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "event": {
            "code": "3",
            "id": 1316146,
            "kind": "event",
            "provider": "Microsoft-Windows-Sysmon"
        },
        "execution": {
            "process_id": 4,
            "thread_id": 496
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Sysmon"
        },
        "message": "Network connection detected:",
        "message_summary": "Network connection detected:",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Microsoft-Windows-Sysmon/Operational",
            "event_data": {
                "DestinationHostname": "www.example.com",
                "DestinationIp": "203.0.113.35",
                "DestinationIsIpv6": "false",
                "DestinationPort": "443",
                "DestinationPortName": "https",
                "Image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
                "Initiated": "true",
                "ProcessGuid": "{00000000-0000-0000-0000-000000000002}",
                "ProcessId": "5204",
                "Protocol": "tcp",
                "RuleName": "-",
                "SourceHostname": "host1.example.com",
                "SourceIp": "10.1.100.11",
                "SourceIsIpv6": "false",
                "SourcePort": "49712",
                "SourcePortName": "-",
                "User": "ACME\\User1",
                "UtcTime": "2025-06-16 18:34:48.966"
            },
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{5770385f-c22a-43e0-bf4c-06f5698ffbd9}",
            "provider_name": "Microsoft-Windows-Sysmon",
            "record_id": 1316146,
            "task": "Network connection detected (rule: NetworkConnect)",
            "task_raw": 3,
            "version": 5
        }
    }
    ```



=== "windows_sysmon_7_image_loaded_all_route"


    ```json
	{
        "@timestamp": "2025-06-16T18:34:48.9666411Z",
        "event": {
            "code": "7",
            "id": 1316146,
            "kind": "event",
            "provider": "Microsoft-Windows-Sysmon"
        },
        "execution": {
            "process_id": 4,
            "thread_id": 496
        },
        "host": {
            "name": "HOST1"
        },
        "log": {
            "level": "Information",
            "level_raw": 0,
            "source": "Microsoft-Windows-Sysmon"
        },
        "message": "Image loaded:",
        "message_summary": "Image loaded:",
        "observer": {
            "vendor": "VirtualMetric"
        },
        "user": {},
        "winlog": {
            "channel": "Microsoft-Windows-Sysmon/Operational",
            "event_data": {
                "Company": "Microsoft Corporation",
                "Description": "Windows Cryptographic Primitives Library",
                "FileVersion": "10.0.19041.1 (WinBuild.160101.0800)",
                "Hashes": "SHA1=ADC83B19E793491B1C6EA0FD8B46CD9F32E592FC,MD5=68B329DA9893E34099C7D8AD5CB9C940,SHA256=01BA4719C80B6FE911B091A7C05124B64EEECE964E09C058EF8F9805DACA546B,IMPHASH=00000000000000000000000000000000",
                "Image": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
                "ImageLoaded": "C:\\Windows\\System32\\bcryptprimitives.dll",
                "OriginalFileName": "bcryptprimitives.dll",
                "ProcessGuid": "{00000000-0000-0000-0000-000000000002}",
                "ProcessId": "5204",
                "Product": "Microsoft Windows Operating System",
                "RuleName": "-",
                "Signature": "Microsoft Windows",
                "SignatureStatus": "Valid",
                "Signed": "true",
                "User": "ACME\\User1",
                "UtcTime": "2025-06-16 18:34:48.966"
            },
            "opcode": "Info",
            "opcode_raw": 0,
            "provider_guid": "{5770385f-c22a-43e0-bf4c-06f5698ffbd9}",
            "provider_name": "Microsoft-Windows-Sysmon",
            "record_id": 1316146,
            "task": "Image loaded (rule: ImageLoad)",
            "task_raw": 7,
            "version": 3
        }
    }
    ```



