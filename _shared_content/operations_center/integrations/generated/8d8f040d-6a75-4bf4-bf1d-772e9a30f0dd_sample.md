
### Raw Events Samples { data-search-exclude }

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


=== "test_access_logs_001"

    ```
	{
        "agent": {
            "version": "1.8.0"
        },
        "rflId": 1,
        "ipSrc": "192.0.2.1",
        "description": "EDR connected 1.8.0",
        "uid": "a0000001-1111-4222-8333-000000000001;linux;Host1;example.org",
        "uuid__": "a0000001-1111-4222-8333-000000000001",
        "os_release__": "debian 10.8",
        "eventName": "access_logs",
        "tag": "TRI_AAA_LIN",
        "id": 1000000005,
        "egKBId": 130151001000002,
        "os_architecture__": "x86_64",
        "os_server__": true,
        "lvl": 1,
        "tehtris": {
            "destination": {
                "ip": "198.51.100.1"
            },
            "host": {
                "name": [
                    "Host1"
                ],
                "id": [
                    "Host1"
                ]
            },
            "enrichment": {
                "tags": []
            },
            "source": {
                "ip": "192.0.2.1"
            },
            "event": {
                "ingested": "2026-12-29T09:00:12.020381388Z"
            },
            "groupIds": []
        },
        "ipDst": "198.51.100.1",
        "module": "das",
        "hostname__": "Host1",
        "os__": "linux",
        "domain__": "example.org",
        "submodule__": "accesslog",
        "os_version__": "4.19.0",
        "time": "2026-12-29T09:00:07.491765+00:00"
    }
    ```



=== "test_access_logs_002"

    ```
	﻿{"eventName": "access_logs", "rflId": 1, "id": 1000000004, "time": "2026-12-23T10:51:56.594987+00:00", "lvl": 2, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130151001000001, "description": "EDR connected for the first time 1.8.0", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;", "os__": "windows", "tag": "TRI_AAA_WIN", "os_architecture__": "x86_64", "os_release__": "11", "submodule__": "accesslog", "uuid__": "a0000001-1111-4222-8333-000000000001", "os_server__": false, "os_version__": "10.0.22621", "hostname__": "Host1", "domain__": "", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: New agent registered", "egKBFamily": "Connection"}
    ```



=== "test_antivirus_001"

    ```
	{
        "rflId": 1,
        "time": "2022-10-28T12:03:08.954602+00:00",
        "lvl": 4,
        "module": "das",
        "eventName": "antivirusAlert",
        "ipSrc": "1.2.3.4",
        "ipDst": "5.6.7.8",
        "egKBId": 130161020000004,
        "domain__": "example.org",
        "location": "Task: \\Microsoft\\Windows\\InstallService\\ScanForUpdates",
        "atime": "2022-10-28T06:47:03.009122+00:00",
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "pid": null,
        "description": "Antivirus detection: 1/65 (1%)\nAutostart entry",
        "username": null,
        "hostname__": "host.example.com",
        "os_architecture__": "x86_64",
        "os_release__": "10",
        "hash_last_update": "2022-10-27T14:45:12.038340+00:00",
        "tags": "",
        "cmdline": "C:\\Windows\\System32\\InstallServiceTasks.dll",
        "uid": "a262506e-3c9e-4afe-9233-f2335167ea86;windows;host.example.com",
        "total": 65,
        "ppid": null,
        "ctime": "2021-09-13T07:11:02.365029+00:00",
        "os__": "windows",
        "os_version__": "10.0.19041",
        "positives": 1,
        "os_server__": false,
        "pCreateDatetime": null,
        "uuid__": "a262506e-3c9e-4afe-9233-f2335167ea86",
        "path": "C:\\WINDOWS\\System32\\InstallServiceTasks.dll",
        "tag": "TRI_AAA_WIN",
        "mtime": "2021-09-13T07:11:02.349390+00:00",
        "id": 999999999
    }
    ```



=== "test_antivirus_002"

    ```
	﻿{"eventName": "antivirusAlert", "rflId": 1, "id": 1000000024, "time": "2026-12-24T14:12:45.000000+00:00", "lvl": 5, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 131121020000001, "username": "ACME\\john.doe", "domain__": "example.org", "path": "C:\\Users\\john.doe\\AppData\\Local\\Postman\\Postman.exe", "tag": "TRI_AAA_WIN", "ppid": 9248, "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "hash_last_update": "2026-12-24T14:12:45.796882+00:00", "fileVersion__": "12.42.3", "os_version__": "10.0.26200", "positives": 0, "os_release__": "11", "location": "", "tags": "local_blacklist, cti_sbx_score_0", "pid": 9088, "hostname__": "Host1", "signatureType__": "embedded", "originalFilename__": null, "os_architecture__": "x86_64", "description": "Blacklisted program (CUSTOM POLICY)\nTasklist entry\nProcess terminated", "atime": "2026-12-24T14:12:42.971548+00:00", "matches__": [{"policy_uuid": "a0000002-1111-4222-8333-000000000002", "policy_name": "CUSTOM POLICY", "policy_type": "global_policy"}], "total": 7, "uuid__": "a0000001-1111-4222-8333-000000000001", "cmdline": "\"C:\\Users\\john.doe\\AppData\\Local\\Postman\\Postman.exe\" ", "pCreateDatetime": "2026-12-24T14:12:42.906710+00:00", "mtime": "2026-12-23T09:54:42.510251+00:00", "productName__": "Postman", "submodule__": "process_mon.processes", "os__": "windows", "publisherName__": "O=Postman, Inc.,L=San Francisco,S=California,C=US", "signatureStatus__": "valid", "ctime": "2026-11-16T12:48:55.559928+00:00", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "os_server__": false, "appName": "EDR 1", "appType": "ENDP", "egKBName": " Endpoint Security: Kill on a malicious program (blacklist)", "egKBFamily": "Antivirus", "mitreTechs": "T1027|Obfuscated Files or Information,T1036|Masquerading,T1542.002|Pre-OS Boot: Component Firmware,T1566.001|Phishing: Spearphishing Attachment,T1566.002|Phishing: Spearphishing Link,T1574.001|Hijack Execution Flow: DLL Search Order Hijacking,T1574.010|Hijack Execution Flow: Services File Permissions Weakness,T1082|System Information Discovery,T1083|File and Directory Discovery,T1129|Shared Modules,T1614|System Location Discovery,T1059|Command and Scripting Interpreter", "mitreTacs": "TA0007|Discovery,TA0002|Execution", "mitreVersion": "15.1"}
    ```



=== "test_antivirus_003"

    ```
	{
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "rflId": 1,
        "fileVersion__": "15.85.6.0",
        "pid": 12084,
        "pCreateDatetime": "2026-12-22T15:56:17.868368+00:00",
        "mtime": "2026-12-21T22:08:50.901541+00:00",
        "path": "C:\\Program Files (x86)\\TeamViewer\\TeamViewer_Service.exe",
        "uuid__": "a0000001-1111-4222-8333-000000000001",
        "originalFilename__": "TeamViewer_Service.exe",
        "cmdline": "\"C:\\Program Files (x86)\\TeamViewer\\TeamViewer_Service.exe\"",
        "eventName": "antivirusAlert",
        "ctime": "2023-07-09T08:29:57.129347+00:00",
        "tag": "TRI_AAA_WIN",
        "id": 1000000025,
        "os_architecture__": "x86_64",
        "lvl": 5,
        "atime": "2026-12-22T15:55:53.985961+00:00",
        "signatureStatus__": "valid",
        "tehtris": {
            "enrichment": {
                "tags": []
            },
            "process": {
                "parent": {
                    "pid": "708"
                },
                "pid": "12084",
                "executable": "C:\\\\Program Files (x86)\\\\TeamViewer\\\\TeamViewer_Service.exe",
                "command_line": "\\\"C:\\\\Program Files (x86)\\\\TeamViewer\\\\TeamViewer_Service.exe\\\""
            },
            "file": {
                "hash": {
                    "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
                    "original": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"
                }
            },
            "destination": {
                "ip": "198.51.100.1"
            },
            "host": {
                "name": [
                    "Host1"
                ],
                "id": [
                    "Host1"
                ]
            },
            "source": {
                "ip": "192.0.2.1"
            },
            "event": {
                "ingested": "2026-12-22T15:59:38.398279904Z"
            },
            "user": {
                "name": [
                    "NT AUTHORITY\\\\Syst\u00e8me"
                ]
            },
            "groupIds": []
        },
        "module": "das",
        "ppid": 708,
        "tags": "cti_sbx_score_20",
        "os_version__": "10.0.17763",
        "ipSrc": "192.0.2.1",
        "publisherName__": "O=TeamViewer Germany GmbH,L=G\u00f6ppingen,S=,C=DE",
        "description": "Antivirus detection: 1/7 (14%)\nTasklist entry",
        "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org",
        "total": 7,
        "hash_last_update": "2026-12-22T15:59:33.891155+00:00",
        "os_release__": "Server 2019",
        "positives": 1,
        "egKBId": 130161020000005,
        "productName__": "TeamViewer Host",
        "os_server__": true,
        "ipDst": "198.51.100.1",
        "mitre__": [],
        "signatureType__": "embedded",
        "hostname__": "Host1",
        "os__": "windows",
        "domain__": "example.org",
        "submodule__": "process_mon.processes",
        "location": "",
        "time": "2026-12-22T15:59:33.000000+00:00",
        "threat": {
            "technique": {
                "name": [
                    "Obfuscated Files or Information",
                    "Masquerading",
                    "Pre-OS Boot: Component Firmware",
                    "Phishing: Spearphishing Attachment",
                    "Phishing: Spearphishing Link",
                    "Hijack Execution Flow: DLL Search Order Hijacking",
                    "Hijack Execution Flow: Services File Permissions Weakness"
                ],
                "id": [
                    "T1027",
                    "T1036",
                    "T1542.002",
                    "T1566.001",
                    "T1566.002",
                    "T1574.001",
                    "T1574.010"
                ]
            },
            "framework": "MITRE ATT&CK v15.1",
            "tactic": {
                "name": [
                    "Defense Evasion",
                    "Initial Access"
                ],
                "id": [
                    "TA0005",
                    "TA0001"
                ]
            }
        },
        "username": "NT AUTHORITY\\Syst\u00e8me"
    }
    ```



=== "test_antivirus_004"

    ```
	{
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "rflId": 1,
        "pid": 2059449,
        "pCreateDatetime": "2026-12-29T09:16:02.200000+00:00",
        "mtime": "2021-01-29T19:38:55.000000+00:00",
        "path": "/usr/bin/sshpass",
        "cmdline": "sshpass -p xxxxxxxx ssh -p 22 -l john.doe -o StrictHostKeyChecking=no 192.0.2.10 ls -ld /var/spool/exim4/input/* | grep -v '^d' | wc -l",
        "uuid__": "a0000001-1111-4222-8333-000000000001",
        "eventName": "antivirusAlert",
        "ctime": "2026-03-29T12:47:15.438859+00:00",
        "tag": "TRI_AAA_LIN",
        "id": 1000000028,
        "os_architecture__": "x86_64",
        "lvl": 4,
        "atime": "2026-12-28T13:17:10.539136+00:00",
        "tehtris": {
            "enrichment": {
                "tags": []
            },
            "process": {
                "parent": {
                    "pid": "2059433"
                },
                "pid": "2059449",
                "executable": "/usr/bin/sshpass",
                "command_line": "sshpass -p xxxxxxxx ssh -p 22 -l john.doe -o StrictHostKeyChecking=no 192.0.2.10 ls -ld /var/spool/exim4/input/* | grep -v '^d' | wc -l"
            },
            "file": {
                "hash": {
                    "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
                    "original": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"
                }
            },
            "destination": {
                "ip": "198.51.100.1"
            },
            "host": {
                "name": [
                    "Host1"
                ],
                "id": [
                    "Host1"
                ]
            },
            "source": {
                "ip": "192.0.2.1"
            },
            "event": {
                "ingested": "2026-12-29T09:16:08.991766287Z"
            },
            "user": {
                "name": [
                    "john.doe"
                ]
            },
            "groupIds": []
        },
        "module": "das",
        "ppid": 2059433,
        "tags": "",
        "os_version__": "6.8.0",
        "ipSrc": "192.0.2.1",
        "description": "Antivirus detection: 1/60 (1%)\nTasklist entry",
        "uid": "a0000001-1111-4222-8333-000000000001;linux;Host1;example.org",
        "hash_last_update": "2026-12-29T07:45:16.250422+00:00",
        "total": 60,
        "os_release__": "Ubuntu 24.04 noble",
        "positives": 1,
        "egKBId": 130161020000004,
        "os_server__": true,
        "ipDst": "198.51.100.1",
        "mitre__": [],
        "hostname__": "Host1",
        "os__": "linux",
        "domain__": "example.org",
        "submodule__": "process_mon.processes",
        "location": "",
        "time": "2026-12-29T09:16:03.419278+00:00",
        "threat": {
            "technique": {
                "name": [
                    "Obfuscated Files or Information",
                    "Masquerading",
                    "Pre-OS Boot: Component Firmware",
                    "Phishing: Spearphishing Attachment",
                    "Phishing: Spearphishing Link",
                    "Hijack Execution Flow: DLL Search Order Hijacking",
                    "Hijack Execution Flow: Services File Permissions Weakness"
                ],
                "id": [
                    "T1027",
                    "T1036",
                    "T1542.002",
                    "T1566.001",
                    "T1566.002",
                    "T1574.001",
                    "T1574.010"
                ]
            },
            "framework": "MITRE ATT&CK v15.1",
            "tactic": {
                "name": [
                    "Initial Access",
                    "Defense Evasion"
                ],
                "id": [
                    "TA0001",
                    "TA0005"
                ]
            }
        },
        "username": "john.doe"
    }
    ```



=== "test_event_log_001"

    ```
	﻿{"eventName": "eventLog", "rflId": 1, "id": 1000000009, "time": "2026-12-24T09:04:04.832975+00:00", "lvl": 7, "module": "sem", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 311111000000003, "correlated_events": 3, "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "description": "The user account Host1\\john.doe have been locked after multiples logon fails (bad password) on the same host Host1.example.org", "alert_type": "[Windows] User account locked out multiple times (EventID 4740)", "tag": "TRI_AAA_WIN", "diagnosis": "Someone may have tried to steal an account and locked it multiple times on the same host. Please check the origin of these lockouts."}
    ```



=== "test_event_log_002"

    ```
	﻿{"eventName": "eventLog", "rflId": 1, "id": 1000000011, "time": "2026-12-29T06:26:15.543171+00:00", "lvl": 7, "module": "sem", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 311111210000002, "alert_type": "[Windows AppLocker] Binary blocked (EXE and DLL)", "diagnosis": "Applocker (EXE and DLL): a binary was not allowed to run.\nAlert algorithm: An amount of logs as configured in the \"threshold\" variable and in the time interval defined in the \"time\" variable with the following conditions:\n\t- Field \"EventID\" has the value 8004\n\t- Field \"SourceName\" has the value \"Microsoft-Windows-AppLocker\"\n\t- Field \"FilePath\" is not one of the values in the \"file_path_whitelist\" variable and has the same value for every log\n\t- Field \"Hostname\" has the same value for every log", "correlated_events": 2995, "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "description": "A binary was blocked on host Host1.example.org.\nMessage: L\u2019ex\u00e9cution de %PROGRAMFILES%\\MICROSOFT\\EDGE\\APPLICATION\\MSEDGE.EXE a \u00e9t\u00e9 emp\u00each\u00e9e.\u0000\u0000", "tag": "TRI_AAA_WIN", "appName": "EDR 1", "appType": "ENDP", "egKBName": "[Windows AppLocker] Binary blocked (EXE and DLL)", "egKBFamily": "AppLocker", "mitreTechs": "T1027|Obfuscated Files or Information,T1027.002|Obfuscated Files or Information: Software Packing,T1036|Masquerading,T1542.002|Pre-OS Boot: Component Firmware,T1566.001|Phishing: Spearphishing Attachment,T1566.002|Phishing: Spearphishing Link,T1574.001|Hijack Execution Flow: DLL Search Order Hijacking,T1574.010|Hijack Execution Flow: Services File Permissions Weakness", "mitreTacs": "TA0001|Initial Access,TA0005|Defense Evasion", "mitreVersion": "15.1"}
    ```



=== "test_event_log_003"

    ```
	﻿{"eventName": "eventLog", "rflId": 1, "id": 1000000012, "time": "2026-12-23T14:26:10.293179+00:00", "lvl": 5, "module": "sem", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 311131030000001, "correlated_events": 1, "alert_type": "[Windows] Audit or event log cleared", "tag": "TRI_AAA_WIN", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "description": "An unknown user\\An unknown user cleared audit logs on host Host1.example.org.", "diagnosis": "An Audit or Event log has been cleared.\nAlert algorithm: An amount of logs as configured in the \"threshold\" variable and in the time interval defined in the \"time\" variable with the following conditions:\n- Field \"EventID\" has the value 1102 or 104\n- Field \"SourceName\" has the value \"Microsoft-Windows-Eventlog\"\n- Field \"SubjectUserName\" has the same value for every log\n- Field \"Hostname\" has the same value for every log", "appName": "EDR 1", "appType": "ENDP", "egKBName": "[Windows] Audit or event log cleared", "egKBFamily": "Log files", "mitreTechs": "T1070|Indicator Removal,T1070.001|Indicator Removal: Clear Windows Event Logs", "mitreTacs": "TA0005|Defense Evasion", "mitreVersion": "15.1"}
    ```



=== "test_event_log_004"

    ```
	﻿{"eventName": "eventLog", "rflId": 1, "id": 1000000013, "time": "2026-12-22T12:44:16.068626+00:00", "lvl": 6, "module": "sem", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 311141140000001, "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "tag": "TRI_AAA_WIN", "alert_type": "[Windows Defender] Windows Defender disabled", "correlated_events": 1, "description": "Microsoft Defender Antivirus Real-time Protection scanning for malware and other potentially unwanted software was disabled.\u0000\u0000", "diagnosis": "Windows Defender real-time protection is disabled on host Host1.example.org. It shall be reactivated as soon as possible in order to enable protection on host.\nAlert algorithm:\n\t- The field 'SourceName' has the value 'Microsoft-Windows-Windows Defender' or 'Microsoft Antimalware'\n\t- The field 'EventID' has the value 5001, 5010, 5012 or 5101"}
    ```



=== "test_event_log_005"

    ```
	﻿{"eventName": "eventLog", "rflId": 1, "id": 1000000010, "time": "2026-12-23T07:47:28.381576+00:00", "lvl": 7, "module": "sem", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 311111140000002, "correlated_events": 1, "description": "Antivirus Microsoft Defender a d\u00e9tect\u00e9 un logiciel malveillant ou potentiellement ind\u00e9sirable.\r\n Pour plus d\u2019informations, reportez-vous aux \u00e9l\u00e9ments suivants :\r\nhttps://go.microsoft.com/fwlink/?linkid=37020&name=HackTool:Win32/WirelessKeyview!MTB&threatid=2147981158&enterprise=1\r\n \tNom : HackTool:Win32/WirelessKeyview!MTB\r\n \tID : 2147981158\r\n \tGravit\u00e9 : \u00c9lev\u00e9e\r\n \tCat\u00e9gorie : Outil\r\n \tChemin : file:_C:\\Users\\john.doe\\AppData\\Local\\Temp\\a0000001-1111-4222-8333-000000000001_wirelesskeyview-x64.zip.d6c\\WirelessKeyView.exe\r\n \tOrigine de la d\u00e9tection : Ordinateur local\r\n \tType de d\u00e9tection : Concret\r\n \tSource de d\u00e9tection : Syst\u00e8me\r\n \tUtilisateur : NT AUTHORITY\\Syst\u00e8me\r\n \tNom du processus : Unknown\r\n \tVersion de la veille de s\u00e9curit\u00e9 : AV: 1.467.133.0, AS: 1.467.133.0, NIS: 1.467.133.0\r\n \tVersion du moteur : AM: 1.1.26110.10, NIS: 1.1.26110.10\u0000\u0000", "tag": "TRI_AAA_WIN", "diagnosis": "The antimalware platform detected malware or other potentially unwanted software.\nAlert algorithm:\n\t- The field 'EventID' has the value 1116\n\t- The field 'SourceName' has the value 'Microsoft-Windows-Windows Defender' or 'Microsoft Antimalware'\n\t- The field 'Path' contains the value 'file:_'", "uid": "a0000002-1111-4222-8333-000000000002;windows;Host1;example.org", "alert_type": "[Windows Defender] Malware found by antimalware platform", "appName": "EDR 1", "appType": "ENDP", "egKBName": "[Windows Defender] Malware found by antimalware platform", "egKBFamily": "Windows Defender", "mitreTechs": "T1027|Obfuscated Files or Information,T1027.002|Obfuscated Files or Information: Software Packing,T1036|Masquerading,T1542.002|Pre-OS Boot: Component Firmware,T1566.001|Phishing: Spearphishing Attachment,T1566.002|Phishing: Spearphishing Link,T1574.001|Hijack Execution Flow: DLL Search Order Hijacking,T1574.010|Hijack Execution Flow: Services File Permissions Weakness", "mitreTacs": "TA0001|Initial Access,TA0005|Defense Evasion", "mitreVersion": "15.1"}
    ```



=== "test_heuristic_001"

    ```
	{
        "rflId": 1,
        "time": "2022-10-28T11:58:20.377350+00:00",
        "lvl": 5,
        "module": "das",
        "eventName": "HeuristicAlert",
        "ipSrc": "1.2.3.4",
        "ipDst": "5.6.7.8",
        "egKBId": 130181011000003,
        "ppid": 14172,
        "os_architecture__": "x86_64",
        "description": "Suspect spawn tree detected\n\u2500 (host.example.com\\doe-j) C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe (14172)\n\u2500\u2500 (host.example.com\\doe-j) C:\\Windows\\System32\\cmd.exe (10544)\n\nNo remediation taken",
        "os_version__": "10.0.19041",
        "pCreateDatetime": "2022-10-28T11:45:14.751830+00:00",
        "path": "C:\\Windows\\System32\\cmd.exe",
        "os_server__": false,
        "os__": "windows",
        "domain__": "example.org",
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "uuid__": "5c3ff0bc-5101-4152-a330-923e569c9229",
        "os_release__": "10",
        "username": "host.example.com\\doe-j",
        "cmdline": "C:\\WINDOWS\\system32\\cmd.exe /d /c \"C:\\Users\\doe-j\\AppData\\Local\\Programs\\Fake Company\\program.exe\" chrome-extension://aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/ --parent-window=0 < \\\\.\\pipe\\LOCAL\\1111111111111111111111111111111111111111 > \\\\.\\pipe\\LOCAL\\11111111111111111111111111111111111111111",
        "location": "",
        "hostname__": "host.example.com",
        "uid": "5c3ff0bc-5101-4152-a330-923e569c9229;windows;host.example.com",
        "tag": "TRI_AAA_WIN",
        "pid": 10544,
        "id": 888888888
    }
    ```



=== "test_heuristic_002"

    ```
	{
        "rflId": 1,
        "time": "2022-10-28T14:49:14.869905+00:00",
        "lvl": 6,
        "module": "das",
        "eventName": "HeuristicAlert",
        "ipSrc": "1.2.3.4",
        "ipDst": "5.6.7.8",
        "egKBId": 130171010000001,
        "ppid": 12296,
        "os_architecture__": "x86_64",
        "description": "Application policy: COPS WINDOWS v2 ([I] T1204.001 User Execution: Web requests from unusual sources)",
        "os_version__": "10.0.19041",
        "pCreateDatetime": "2022-10-28T14:31:26.157008+00:00",
        "path": "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\106.0.1370.52\\identity_helper.exe",
        "os_server__": false,
        "os__": "windows",
        "domain__": "example.org",
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "uuid__": "5c3ff0bc-5101-4152-a330-923e569c9229",
        "os_release__": "10",
        "username": "host.example.com\\doe-j",
        "cmdline": "\"C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\106.0.1370.52\\identity_helper.exe\" --type=utility --utility-sub-type=winrt_app_id.mojom.WinrtAppIdService --lang=fr --service-sandbox-type=none --unsafely-treat-insecure-origin-as-secure=http://example.com,http://astgedgecq.region.local,http://astgedrheq.region.local,http://astgedrhep.region.local --mojo-platform-channel-handle=3564 --field-trial-handle=2140,i,6139612544440408755,5345815150035985187,131072 /prefetch:8",
        "location": "",
        "hostname__": "host.example.com",
        "uid": "5c3ff0bc-5101-4152-a330-923e569c9229;windows;host.example.com",
        "tag": "TRI_AAA_WIN",
        "pid": 2424,
        "id": 666666666
    }
    ```



=== "test_heuristic_003"

    ```
	{
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "rflId": 1,
        "ipSrc": "192.0.2.1",
        "description": "Cyberia detected a threat: 42.09% - (Medium)\nNo remediation taken\nTasklist entry\nEngine version: CYL-1.1.0\nEngine ring: Pilot version",
        "pid": 62744,
        "pCreateDatetime": "2026-12-23T05:34:06.790000+00:00",
        "confidence_threshold__": "Medium",
        "uid": "a0000001-1111-4222-8333-000000000001;linux;Host1;",
        "path": "/var/quest/kace/modules/clientidentifier/clientidentifier",
        "cmdline": "/var/quest/kace/modules/clientidentifier/clientidentifier",
        "uuid__": "a0000001-1111-4222-8333-000000000001",
        "os_release__": "Ubuntu 24.04 noble",
        "eventName": "HeuristicAlert",
        "tag": "TRI_AAA_LIN",
        "id": 1000000018,
        "egKBId": 130161010000001,
        "ai_engine_version__": "CYL-1.1.0",
        "os_architecture__": "x86_64",
        "os_server__": true,
        "lvl": 7,
        "tehtris": {
            "enrichment": {
                "tags": []
            },
            "process": {
                "parent": {
                    "pid": "62711"
                },
                "pid": "62744",
                "executable": "/var/quest/kace/modules/clientidentifier/clientidentifier",
                "command_line": "/var/quest/kace/modules/clientidentifier/clientidentifier"
            },
            "file": {
                "hash": {
                    "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
                    "original": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"
                }
            },
            "destination": {
                "ip": "198.51.100.1"
            },
            "host": {
                "name": [
                    "Host1"
                ],
                "id": [
                    "Host1"
                ]
            },
            "source": {
                "ip": "192.0.2.1"
            },
            "event": {
                "ingested": "2026-12-23T05:34:15.958732572Z"
            },
            "user": {
                "name": [
                    "root"
                ]
            },
            "groupIds": []
        },
        "ipDst": "198.51.100.1",
        "confidence__": 42.09,
        "module": "das",
        "hostname__": "Host1",
        "ppid": 62711,
        "os__": "linux",
        "domain__": "",
        "submodule__": "cyberia",
        "os_version__": "6.8.0",
        "time": "2026-12-23T05:34:08.177343+00:00",
        "threat": {
            "technique": {
                "name": [
                    "Obfuscated Files or Information",
                    "Subvert Trust Controls: Code Signing",
                    "Phishing"
                ],
                "id": [
                    "T1027",
                    "T1553.002",
                    "T1566"
                ]
            },
            "framework": "MITRE ATT&CK v15.1",
            "tactic": {
                "name": [
                    "Initial Access",
                    "Defense Evasion"
                ],
                "id": [
                    "TA0001",
                    "TA0005"
                ]
            }
        },
        "username": "root"
    }
    ```



=== "test_heuristic_004"

    ```
	{
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "rflId": 1,
        "fileVersion__": "10.0.26100.9818 (WinBuild.160101.0800)",
        "pid": 13916,
        "pCreateDatetime": "2026-12-29T09:17:38.702428+00:00",
        "path": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe",
        "originalFilename__": "PowerShell.EXE.MUI",
        "cmdline": "C:\\WINDOWS\\System32\\WindowsPowerShell\\v1.0\\powershell.exe -NonInteractive -NoProfile -file \"C:\\ProgramData\\Quest\\KACE\\kbots_cache\\packages\\kbots\\4\\tpm_inventory.ps1\" -outputFile \"C:\\ProgramData\\Quest\\KACE\\ps_results.txt\"",
        "uuid__": "a0000001-1111-4222-8333-000000000001",
        "eventName": "HeuristicAlert",
        "tag": "TRI_AAA_WIN",
        "id": 1000000019,
        "os_architecture__": "x86_64",
        "lvl": 4,
        "signatureStatus__": "valid",
        "tehtris": {
            "enrichment": {
                "tags": []
            },
            "process": {
                "parent": {
                    "pid": "276"
                },
                "pid": "13916",
                "executable": "C:\\\\Windows\\\\System32\\\\WindowsPowerShell\\\\v1.0\\\\powershell.exe",
                "command_line": "C:\\\\WINDOWS\\\\System32\\\\WindowsPowerShell\\\\v1.0\\\\powershell.exe -NonInteractive -NoProfile -file \\\"C:\\\\ProgramData\\\\Quest\\\\KACE\\\\kbots_cache\\\\packages\\\\kbots\\\\4\\\\tpm_inventory.ps1\\\" -outputFile \\\"C:\\\\ProgramData\\\\Quest\\\\KACE\\\\ps_results.txt\\\""
            },
            "file": {
                "hash": {
                    "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
                    "original": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"
                }
            },
            "destination": {
                "ip": "198.51.100.1"
            },
            "host": {
                "name": [
                    "Host1"
                ],
                "id": [
                    "Host1"
                ]
            },
            "source": {
                "ip": "192.0.2.1"
            },
            "event": {
                "ingested": "2026-12-29T09:17:43.960528265Z"
            },
            "user": {
                "name": [
                    "NT AUTHORITY\\\\Syst\u00e8me"
                ]
            },
            "groupIds": []
        },
        "module": "das",
        "ppid": 276,
        "os_version__": "10.0.26200",
        "ipSrc": "192.0.2.1",
        "publisherName__": "O=Microsoft Corporation,L=Redmond,S=Washington,C=US",
        "description": "Blacklist rules (CUSTOM POLICY)\nDLL path: C:\\Windows\\System32\\atl.dll\nDLL sha256: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org",
        "os_release__": "11",
        "egKBId": 130171010000001,
        "productName__": "Syst\u00e8me d'exploitation Microsoft\u00ae Windows\u00ae",
        "os_server__": false,
        "ipDst": "198.51.100.1",
        "signatureType__": "catalog",
        "hostname__": "Host1",
        "os__": "windows",
        "matches__": [
            {
                "policy_name": "CUSTOM POLICY",
                "policy_uuid": "a0000002-1111-4222-8333-000000000002",
                "policy_type": "global_policy"
            }
        ],
        "domain__": "example.org",
        "submodule__": "process_mon.libraries",
        "time": "2026-12-29T09:17:40.856806+00:00",
        "threat": {
            "technique": {
                "name": [
                    "Windows Management Instrumentation",
                    "Scheduled Task/Job",
                    "Command and Scripting Interpreter",
                    "Native API",
                    "Trusted Developer Utilities Proxy Execution",
                    "Shared Modules",
                    "User Execution",
                    "System Script Proxy Execution",
                    "System Binary Proxy Execution",
                    "XSL Script Processing",
                    "System Services"
                ],
                "id": [
                    "T1047",
                    "T1053",
                    "T1059",
                    "T1106",
                    "T1127",
                    "T1129",
                    "T1204",
                    "T1216",
                    "T1218",
                    "T1220",
                    "T1569"
                ]
            },
            "framework": "MITRE ATT&CK v15.1",
            "tactic": {
                "name": [
                    "Defense Evasion",
                    "Privilege Escalation",
                    "Execution"
                ],
                "id": [
                    "TA0005",
                    "TA0004",
                    "TA0002"
                ]
            }
        },
        "username": "NT AUTHORITY\\Syst\u00e8me"
    }
    ```



=== "test_heuristic_005"

    ```
	﻿{"eventName": "HeuristicAlert", "rflId": 1, "id": 1000000017, "time": "2026-12-29T09:59:02.184755+00:00", "lvl": 8, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130131010000003, "submodule__": "lsass_mon", "os_version__": "10.0.20348", "description": "Forbidden lsass access\n\nSource process information:\nSHA256: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b\nSignature status: Signed\nSignatures:\n\tTrend Micro, Inc./DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1/DigiCert Trusted Root G4\n\u2500 (NT AUTHORITY\\SYSTEM) C:\\Windows\\System32\\wininit.exe                                (804)\n\u2500\u2500 (NT AUTHORITY\\SYSTEM) C:\\Windows\\System32\\services.exe                               (956)\n\u2500\u2500\u2500 (NT AUTHORITY\\SYSTEM) C:\\Program Files (x86)\\Trend Micro\\Security Agent\\TmListen.exe (4560)\n\u2500\u2500\u2500\u2500 (NT AUTHORITY\\SYSTEM) C:\\Program Files (x86)\\Trend Micro\\Security Agent\\TMASutility.exe (9752)", "matches__": null, "os__": "windows", "path": "C:\\Program Files (x86)\\Trend Micro\\Security Agent\\TMASutility.exe", "pid": 9752, "originalFilename__": "TMASutil.exe", "domain__": "example.org", "hostname__": "Host1", "signatureStatus__": "valid", "fileVersion__": "20.0.0.1139", "mitre__": null, "publisherName__": "O=Trend Micro, Inc.,L=Da\u2019an District,S=Taipei City,C=TW", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "productName__": "Trend Micro Worry-Free Business Security Agent", "os_architecture__": "x86_64", "username": "NT AUTHORITY\\SYSTEM", "cmdline": "\"C:\\Program Files (x86)\\Trend Micro\\Security Agent\\TMASutility.exe\" -d dummy \"C:\\Program Files (x86)\\Trend Micro\\Security Agent\"", "location": "", "os_server__": true, "uuid__": "a0000001-1111-4222-8333-000000000001", "ppid": 4560, "signatureType__": "embedded", "pCreateDatetime": "2026-12-29T09:58:24.427706+00:00", "os_release__": "Server 2022", "tag": "TRI_AAA_WIN", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"}
    ```



=== "test_heuristic_006"

    ```
	﻿{"eventName": "HeuristicAlert", "rflId": 1, "id": 1000000023, "time": "2026-12-29T07:04:53.350000+00:00", "lvl": 8, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 131171010000001, "publisherName__": "O=Microsoft Corporation,L=Redmond,S=Washington,C=US", "ppid": 14648, "matches__": [{"policy_uuid": "a0000001-1111-4222-8333-000000000001", "policy_name": "[ACME] WINDOWS v1 - POLICY", "policy_type": "application_policy", "rules": [{"name": "[KILL] T1059.001 Command & Scripting Interpreter: Encoded Pwsh", "index": 22}]}], "fileVersion__": "10.0.26100.9818 (WinBuild.160101.0800)", "originalFilename__": "PowerShell.EXE.MUI", "signatureStatus__": "valid", "pid": 23560, "os_server__": false, "path": "C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe", "pCreateDatetime": "2026-12-29T07:04:49.684432+00:00", "cmdline": "powershell.exe -NoLogo -NoProfile -NonInteractive -EncodedCommand WwBTAHkAcwB0AGUAbQAuAE0AZQBkAGkAYQAuAFMAbwB1AG4AZABQAGwAYQB5AGUAcgBdADoAOgBuAGUAdwAoACcAQwA6AFwAUAByAG8AZwByAGEAbQAgAEYAaQBsAGUAcwBcAFcAaQBuAGQAbwB3AHMAQQBwAHAAcwBcAE8AcABlAG4AQQBJAC4AQwBvAGQAZQB4AF8AMgA2AC4AMQAyADEAOAAuADYANwAxADAALgAwAF8AeAA2ADQAXwBfADIAcAAyAG4AcQBzAGQAMABjADcANgBnADAAXABhAHAAcABcAHIAZQBzAG8AdQByAGMAZQBzAFwAYwBvAGQAZQB4AC0AbgBvAHQAaQBmAGkAYwBhAHQAaQBvAG4ALgB3AGEAdgAnACkALgBQAGwAYQB5AFMAeQBuAGMAKAApAA==", "os_architecture__": "x86_64", "hostname__": "Host1", "submodule__": "process_mon.processes", "tag": "TRI_AAA_WIN", "description": "Application policy: [ACME] WINDOWS v1 - POLICY ([KILL] T1059.001 Command & Scripting Interpreter: Encoded Pwsh)\nProcess terminated", "os__": "windows", "username": "ACME\\john.doe", "productName__": "Syst\u00e8me d'exploitation Microsoft\u00ae Windows\u00ae", "os_release__": "11", "uuid__": "a0000002-1111-4222-8333-000000000002", "domain__": "example.org", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "signatureType__": "catalog", "uid": "a0000002-1111-4222-8333-000000000002;windows;Host1;example.org", "os_version__": "10.0.26300", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: Kill on a program (application policy)", "egKBFamily": "Heuristic", "mitreTechs": "T1053|Scheduled Task/Job,T1059|Command and Scripting Interpreter,T1106|Native API,T1127|Trusted Developer Utilities Proxy Execution,T1129|Shared Modules,T1204|User Execution,T1216|System Script Proxy Execution,T1218|System Binary Proxy Execution,T1569|System Services", "mitreTacs": "TA0002|Execution,TA0005|Defense Evasion,TA0004|Privilege Escalation", "mitreVersion": "15.1"}
    ```



=== "test_heuristic_007"

    ```
	﻿{"eventName": "HeuristicAlert", "rflId": 1, "id": 1000000016, "time": "2026-12-29T09:42:40.299314+00:00", "lvl": 5, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130131010000001, "hostname__": "Host1", "os_server__": false, "os_release__": "11", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "cmdline": "\"C:\\Windows\\uus\\AMD64\\MoUsoCoreWorker.exe\" useprivatenamespaces", "fileVersion__": "1510.2610.1012.0", "pCreateDatetime": "2026-12-29T09:42:34.339396+00:00", "path": "C:\\Windows\\UUS\\amd64\\MoUsoCoreWorker.exe", "description": "Privilege escalation detected:\n\u2500 (NT AUTHORITY\\Syst\u00e8me) C:\\Windows\\System32\\wininit.exe (1128)\n\u2500\u2500 (NT AUTHORITY\\Syst\u00e8me) C:\\Windows\\System32\\services.exe (1260)\n\u2500\u2500\u2500 (NT AUTHORITY\\Syst\u00e8me) C:\\Windows\\System32\\svchost.exe (1436)\n\u2500\u2500\u2500\u2500 (NT AUTHORITY\\SERVICE R\u00c9SEAU) C:\\Windows\\System32\\wbem\\WmiPrvSE.exe (7824)\n\u2500\u2500\u2500\u2500\u2500 (ACME\\john.doe) \\\\host2.example.org\\share\\agent\\evagent.exe (8180)\n\u2500\u2500\u2500\u2500\u2500\u2500 (NT AUTHORITY\\Syst\u00e8me) C:\\Windows\\UUS\\amd64\\MoUsoCoreWorker.exe (2292)\nNo remediation taken", "ppid": 8180, "pid": 2292, "os_version__": "10.0.26200", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "productName__": "Microsoft\u00ae Windows\u00ae Operating System", "originalFilename__": "MoUSOCoreWorker.exe", "username": "NT AUTHORITY\\Syst\u00e8me", "submodule__": "process_mon.heuristics", "uuid__": "a0000001-1111-4222-8333-000000000001", "os__": "windows", "tag": "TRI_AAA_WIN", "signatureType__": "embedded", "publisherName__": "O=Microsoft Corporation,L=Redmond,S=Washington,C=US", "signatureStatus__": "valid", "domain__": "example.org", "os_architecture__": "x86_64", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: Privilege escalation detected", "egKBFamily": "Heuristic", "mitreTechs": "T1068|Exploitation for Privilege Escalation,T1134|Access Token Manipulation,T1548|Abuse Elevation Control Mechanism", "mitreTacs": "TA0005|Defense Evasion,TA0004|Privilege Escalation", "mitreVersion": "15.1"}
    ```



=== "test_heuristic_008"

    ```
	﻿{"eventName": "HeuristicAlert", "rflId": 1, "id": 1000000020, "time": "2026-12-24T06:11:05.903921+00:00", "lvl": 9, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130171010000002, "hostname__": "Host1", "fileVersion__": "24.1.150", "uuid__": "a0000001-1111-4222-8333-000000000001", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "signatureType__": "embedded", "os_release__": "11", "productName__": "MindManager", "os_server__": false, "os_version__": "10.0.26200", "signatureStatus__": "valid", "publisherName__": "O=Alludo (COREL CORPORATION),L=Ottawa,S=Ontario,C=CA", "os__": "windows", "tag": "TRI_AAA_WIN", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "location": "Task: \\MindManagerV24 Notifications Check {S-1-5-21-1111111111-2222222222-3333333333-1001}", "originalFilename__": "MmProductNotification.dll", "path": "C:\\Program Files (x86)\\MindManager 24\\MmProductNotifications.dll", "cmdline": "rundll32.exe \"C:\\Program Files (x86)\\MindManager 24\\MmProductNotifications.dll\",_InvokeNotificationsShellable@16", "os_architecture__": "x86_64", "domain__": "example.org", "description": "Application policy: WINDOWS Detection Policy (Raspberry Robin2)\nAutoStarts: modification", "matches__": [{"policy_uuid": "a0000002-1111-4222-8333-000000000002", "policy_name": "WINDOWS Detection Policy", "policy_type": "application_policy", "rules": [{"name": "Raspberry Robin2", "index": 24}]}], "submodule__": "autostart", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: AutoStarts application policy alert", "egKBFamily": "Heuristic", "mitreTechs": "T1037|Boot or Logon Initialization Scripts,T1053|Scheduled Task/Job,T1546|Event Triggered Execution,T1547|Boot or Logon Autostart Execution", "mitreTacs": "TA0004|Privilege Escalation", "mitreVersion": "15.1"}
    ```



=== "test_heuristic_009"

    ```
	﻿{"eventName": "HeuristicAlert", "rflId": 1, "id": 1000000022, "time": "2026-12-29T01:34:13.977024+00:00", "lvl": 8, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 131121030000001, "os_release__": "11", "hostname__": "Host1", "os_server__": false, "submodule__": "powershell_watch", "matches__": [{"policy_name": "TEHTRIS", "policy_type": "application_policy", "rules": [{"name": "Malicious Strings"}]}], "uuid__": "a0000001-1111-4222-8333-000000000001", "os__": "windows", "tag": "TRI_AAA_WIN", "path": "C:\\WINDOWS\\system32\\config\\systemprofile\\ScriptLaunchCache\\Update.ps1", "description": "A malicious PowerShell script has been detected\nDetected rule: TEHTRIS - Malicious Strings\nProcess terminated\n\nScript block:\nusing module .\\Config.psm1\nusing module .\\Json.psm1\n\nSet-StrictMode -Version Latest\n$ErrorActionPreference = \"Stop\"\n\nImport-Module (Join-Path $PSScriptRoot \"Events.psm1\") -Scope Local\n\n# Get any MSIs present.\n$MsiCandidates = $null\n\ntry {\n    $MsiCandidates = @(Get-Item \"c:\\Rigel\\AdminHookScripts\\*.msi\")\n} catch {\n    Write-EventLog @EVLUpdateNoFolder\n    exit\n}\n\n# Zero? Nothing to do.\nif ($MsiCandidates.Count -eq 0) {\n    Write-EventLog @EVLUpdateNoUpdates\n    exit\n}\n\n# More than one? Log an error and clear them out.\nif ($MsiCandidates.Count -gt 1) {\n    $MsiCandidates | Remove-Item\n    Write-EventLog @EVLUpdateMultipleFiles\n    exit\n}\n\n# Exactly one. That's our target.\n# Log our selection.\n# We have to do a hard cast to string here, otherwise other consumers\n# may complain about type mismatches.\n$Msi = [string]$MsiCandidates[0]\nWrite-EventLogTemplate $EVLUpdateTargetMsi @($Msi)\n$UnpackPath = join-path $env:TEMP (new-guid)\n\nfunction Remove-UpdateFiles\n{\n    if (Test-Path $script:Msi) \n[... truncated ...]\n# FAKE_SIGNATURE", "pid": 14324, "os_version__": "10.0.26100", "domain__": "", "os_architecture__": "x86_64", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: Tree Kill on a malicious program (powershell)", "egKBFamily": "Powershell", "mitreTechs": "T1059.001|Command and Scripting Interpreter: PowerShell", "mitreTacs": "TA0002|Execution", "mitreVersion": "15.1"}
    ```



=== "test_heuristic_010"

    ```
	﻿{"eventName": "HeuristicAlert", "rflId": 1, "id": 1000000021, "time": "2026-12-29T10:23:52.981097+00:00", "lvl": 5, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130181010000002, "os_server__": false, "os_release__": "11", "registry_key": "HKEY_LOCAL_MACHINE\\SOFTWARE\\POLICIES\\MICROSOFT\\SYSTEMCERTIFICATES\\Root\\Certificates", "hostname__": "Host1", "submodule__": "registry_mon", "uuid__": "a0000001-1111-4222-8333-000000000001", "os__": "windows", "tag": "TRI_AAA_WIN", "description": "Subkey adc83b19e793491b1c6ea0fd8b46cd9f32e592fc of key HKEY_LOCAL_MACHINE\\SOFTWARE\\POLICIES\\MICROSOFT\\SYSTEMCERTIFICATES\\Root\\Certificates was created.\nThis subkey contains the following values:\n - Blob: 0x0400000001000000100000004BE2C9 (truncated) (REG_BINARY)", "os_version__": "10.0.26200", "domain__": "example.org", "os_architecture__": "x86_64", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: Suspicious registry modification (heuristic)", "egKBFamily": "Heuristic", "mitreTechs": "T1003|OS Credential Dumping,T1021|Remote Services,T1112|Modify Registry,T1562|Impair Defenses", "mitreTacs": "TA0008|Lateral Movement,TA0006|Credential Access,TA0005|Defense Evasion", "mitreVersion": "15.1"}
    ```



=== "test_new_host_001"

    ```
	﻿{"eventName": "newHost", "rflId": 1, "id": 1000000008, "time": "2026-12-24T13:17:44.577752+00:00", "lvl": 9, "module": "adt", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 211202000000005, "critical": 15, "high": 24, "medium": 59, "low": 47, "taskID": "1", "product": "Endpoint", "reportHash": "68b329da9893e34099c7d8ad5cb9c940", "info": 4, "reportName": "local audit a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "appName": "EDR 1", "appType": "ENDP", "egKBName": "New host found", "egKBFamily": "Vulnerability Scan"}
    ```



=== "test_oletools_001"

    ```
	{
        "rflId": 1,
        "time": "2022-10-28T15:23:27.128665+00:00",
        "lvl": 5,
        "module": "das",
        "eventName": "oletools",
        "ipSrc": "1.2.3.4",
        "ipDst": "5.6.7.8",
        "egKBId": 130181040000001,
        "domain__": "example.org",
        "uid": "5c3ff0bc-5101-4152-a330-923e569c9229;windows;host.example.com",
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "os__": "windows",
        "maliciousMacro": null,
        "firstTimeMacro": null,
        "unknownMacro": null,
        "description": "URLs detected in a document file\n\nRemediation: no remediation taken\n\nSuspicious URLs:\n- http://example.com",
        "os_version__": "10.0.19041",
        "os_architecture__": "x86_64",
        "os_server__": false,
        "hostname__": "host.example.com",
        "uuid__": "5c3ff0bc-5101-4152-a330-923e569c9229",
        "os_release__": "10",
        "path": "C:\\Users\\doe-j\\AppData\\Local\\Microsoft\\Windows\\INetCache\\Content.Outlook\\AAAAA\\suspicious.docx",
        "tag": "TRI_AAA_WIN",
        "report": "",
        "id": 555555555
    }
    ```



=== "test_oletools_002"

    ```
	{
        "rflId": 1,
        "time": "2022-11-02T08:13:10.566734+00:00",
        "lvl": 6,
        "module": "das",
        "eventName": "oletools",
        "ipSrc": "1.2.3.4",
        "ipDst": "5.6.7.8",
        "egKBId": 130181041000003,
        "os_server__": false,
        "tag": "TRI_AAA_WIN",
        "report": "Document file sha256: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "uid": "5c3ff0bc-5101-4152-a330-923e569c9229;windows;host.example.com",
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "hostname__": "host.example.com",
        "maliciousMacro": 1,
        "os__": "windows",
        "domain__": "example.org",
        "os_version__": "10.0.19041",
        "uuid__": "5c3ff0bc-5101-4152-a330-923e569c9229",
        "description": "Potential malicious VBA code detected in a document file\n- Suspicious macros detected (1)\n\nRemediation: no remediation taken\n\nBehaviors:\n- Suspicious | May run PowerShell commands\n\nSuspicious macros sha1:\n- adc83b19e793491b1c6ea0fd8b46cd9f32e592fc",
        "os_release__": "10",
        "os_architecture__": "x86_64",
        "firstTimeMacro": 0,
        "unknownMacro": 28,
        "path": "C:\\Users\\doe-j\\AppData\\Local\\Analysis\\FUNCRES.XLAM",
        "id": 837562963
    }
    ```



=== "test_oletools_003"

    ```
	﻿{"eventName": "oletools", "rflId": 1, "id": 1000000015, "time": "2026-12-29T11:00:18.716144+00:00", "lvl": 6, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130181041000003, "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "submodule__": "repwatch", "os_version__": "10.0.19044", "description": "Potential malicious VBA code detected in a document file\n- Suspicious macros detected (2)\nNo remediation taken\nBehaviors:\n- Suspicious | May read registry keys\n- Suspicious | May read system environment variables\n- Suspicious | May create a directory\n- Suspicious | May read system environment variables\n\nSuspicious macros sha1:\n- adc83b19e793491b1c6ea0fd8b46cd9f32e592fc\n- adc83b19e793491b1c6ea0fd8b46cd9f32e592fc", "os__": "windows", "os_architecture__": "x86_64", "path": "C:\\Users\\john.doe\\Desktop\\#DOCUMENT \u00e0 copier v1.xlsm", "os_server__": false, "firstTimeMacro": 0, "uuid__": "a0000001-1111-4222-8333-000000000001", "unknownMacro": 11, "domain__": "example.org", "hostname__": "Host1", "maliciousMacro": 2, "os_release__": "10", "tag": "TRI_AAA_WIN", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "report": "Document file sha256: 01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b"}
    ```



=== "test_oletools_004"

    ```
	﻿{"eventName": "oletools", "rflId": 1, "id": 1000000014, "time": "2026-12-29T10:07:02.635855+00:00", "lvl": 5, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130181040000001, "os_architecture__": "x86_64", "description": "URLs detected in a document file\nNo remediation taken\nSuspicious URLs:\n- https://example.com/sites/site1/document1.pdf?CT=1600000000000&amp;OR=ItemsView\n- https://example.com/sites/site1/document1.pdf?CT=1600000000000&amp;OR=ItemsView\n- https://example.com/sites/site1/document1.pdf?CT=1600000000000&amp;OR=ItemsView\n- https://example.com/sites/site1/document2.pdf?CT=1600000000000&amp;OR=ItemsView\n- https://example.com/sites/site1/document1.pdf?CT=1600000000000&amp;OR=ItemsView\n- https://example.com/sites/site1/document1.pdf?CT=1600000000000&amp;OR=ItemsView\n- https://example.com/sites/site1/document3.pdf?CT=1600000000000&amp;OR=ItemsView", "uuid__": "a0000001-1111-4222-8333-000000000001", "submodule__": "repwatch", "os_version__": "10.0.26200", "domain__": "example.org", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "hostname__": "Host1", "report": "", "os__": "windows", "tag": "TRI_AAA_WIN", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "os_release__": "11", "os_server__": false, "path": "c:\\users\\john.doe\\desktop\\document.docx", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: Suspicious URLs found during a security scan (Office) ", "egKBFamily": "Oletools", "mitreTechs": "T1221|Template Injection", "mitreTacs": "TA0005|Defense Evasion", "mitreVersion": "15.1"}
    ```



=== "test_sandbox_001"

    ```
	{
        "rflId": 1,
        "time": "2022-10-28T11:58:20.778323+00:00",
        "lvl": 5,
        "module": "das",
        "eventName": "sandboxAlert",
        "ipSrc": "1.2.3.4",
        "ipDst": "5.6.7.8",
        "egKBId": 130181030000003,
        "ppid": 3520,
        "os_architecture__": "x86_64",
        "description": "Sandbox detection: 45%",
        "os_version__": "10.0.19041",
        "pCreateDatetime": "2022-10-28T11:48:08.373808+00:00",
        "path": "C:\\Program Files\\Vendor\\Product\\program.exe",
        "os_server__": false,
        "os__": "windows",
        "domain__": "example.org",
        "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b",
        "uuid__": "64a2fa85-0852-4745-81d6-0815eb2d5248",
        "os_release__": "10",
        "username": "host.example.com\\doe-j",
        "cmdline": "program.exe",
        "hostname__": "host.example.com",
        "signatures": "45%",
        "uid": "64a2fa85-0852-4745-81d6-0815eb2d5248;windows;host.example.com",
        "tag": "TRI_AAA_WIN",
        "pid": 3920,
        "id": 777777777
    }
    ```



=== "test_sandbox_002"

    ```
	﻿{"eventName": "sandboxAlert", "rflId": 1, "id": 1000000026, "time": "2026-12-29T10:13:01.430814+00:00", "lvl": 7, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130181030000005, "os_version__": "10.0.26200", "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "ppid": 19512, "tag": "TRI_AAA_WIN", "mitre__": ["T1529", "T1071", "T1095", "T1071.001", "T1048", "T1497.003"], "pCreateDatetime": "2026-12-29T10:12:59.771908+00:00", "originalFilename__": null, "os_architecture__": "x86_64", "location__": "", "productName__": null, "fileVersion__": null, "signatures": "70%", "signatureType__": null, "pid": 1968, "os_server__": false, "path": "C:\\WINDOWS\\IMECache\\HealthScripts\\a0000001-1111-4222-8333-000000000001_1\\detect.ps1", "uid": "a0000002-1111-4222-8333-000000000002;windows;Host1;example.org", "domain__": "example.org", "cmdline": "\"C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe\" -NoProfile -executionPolicy bypass -file  \"C:\\WINDOWS\\IMECache\\HealthScripts\\a0000001-1111-4222-8333-000000000001_1\\detect.ps1\" ", "hostname__": "Host1", "os_release__": "11", "signatureStatus__": null, "os__": "windows", "description": "Sandbox detection: 70%\nTasklist entry", "username": "NT AUTHORITY\\SYSTEM", "publisherName__": null, "submodule__": "process_mon.processes", "uuid__": "a0000002-1111-4222-8333-000000000002"}
    ```



=== "test_sandbox_003"

    ```
	﻿{"eventName": "sandboxAlert", "rflId": 1, "id": 1000000027, "time": "2026-12-24T10:30:28.000000+00:00", "lvl": 8, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 131121040000001, "hostname__": "Host1", "uuid__": "a0000001-1111-4222-8333-000000000001", "productName__": null, "ppid": null, "os_server__": false, "publisherName__": null, "tag": "TRI_AAA_WIN", "domain__": "example.org", "pid": null, "username": null, "cmdline": "C:\\Users\\john.doe\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Startup\\BootLog.vbs", "fileVersion__": null, "sha256": "01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b", "signatureType__": null, "os_release__": "11", "pCreateDatetime": null, "signatures": "70%", "location__": "Auto-run file", "signatureStatus__": null, "os_version__": "10.0.26200", "os__": "windows", "originalFilename__": null, "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "path": "C:\\Users\\john.doe\\AppData\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Startup\\BootLog.vbs", "os_architecture__": "x86_64", "description": "Sandbox detection: 70%\nAutostart entry\nFile quarantined", "submodule__": "autostart", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Endpoint Security: Kill and Quarantine on a malicious program (sandbox) ", "egKBFamily": "Sandbox", "mitreTechs": "T1070.004|Indicator Removal: File Deletion,T1562.001|Impair Defenses: Disable or Modify Tools,T1564.001|Hide Artifacts: Hidden Files and Directories,T1057|Process Discovery,T1059|Command and Scripting Interpreter,T1059.001|Command and Scripting Interpreter: PowerShell,T1564.003|Hide Artifacts: Hidden Window", "mitreTacs": "TA0002|Execution,TA0005|Defense Evasion,TA0007|Discovery", "mitreVersion": "15.1"}
    ```



=== "test_usb_001"

    ```
	﻿{"eventName": "usb", "rflId": 1, "id": 1000000001, "time": "2026-12-29T11:06:03.724074+00:00", "lvl": 4, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130171060000001, "os_architecture__": "x86_64", "description": "New USB device detected: None\nDescription: USB Input Device\nManufacturer: Standard system devices\nVendor name: HP, Inc\nDevice name: Elite Keyboard", "class": "HIDClass", "os_version__": "10.0.26200", "submodule__": "usb_watch", "uuid__": "a0000001-1111-4222-8333-000000000001", "domain__": "example.org", "vendor": "03f0", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "hostname__": "Host1", "tag": "TRI_AAA_WIN", "os__": "windows", "serial": "6&1a2b3c4d&0&0001", "product": "034a", "os_release__": "11", "os_server__": false, "appName": "EDR 1", "appType": "ENDP", "egKBName": "New USB device detected", "egKBFamily": "USB", "mitreTechs": "T1052|Exfiltration Over Physical Medium", "mitreTacs": "TA0010|Exfiltration", "mitreVersion": "15.1"}
    ```



=== "test_usb_002"

    ```
	﻿{"eventName": "usb", "rflId": 1, "id": 1000000002, "time": "2026-12-29T09:54:51.088612+00:00", "lvl": 4, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130171060000002, "product": "6860", "os_server__": false, "os_release__": "11", "hostname__": "Host1", "submodule__": "usb_watch", "uuid__": "a0000001-1111-4222-8333-000000000001", "vendor": "04e8", "os__": "windows", "tag": "TRI_AAA_WIN", "install_date": "2026-12-29T09:53:59.414000+00:00", "class": "WPD", "description": "New mobile device (WPD) detected: A17 de John Doe\nDescription: SM-A176B\nManufacturer: samsung\nVendor name: Samsung Electronics Co., Ltd\nDevice name: Galaxy A5 (MTP)", "os_version__": "10.0.26200", "domain__": "example.org", "serial": "6&1a2b3c4d&0&0001", "os_architecture__": "x86_64", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "appName": "EDR 1", "appType": "ENDP", "egKBName": "New USB Windows Portable Device detected", "egKBFamily": "USB", "mitreTechs": "T1052|Exfiltration Over Physical Medium", "mitreTacs": "TA0010|Exfiltration", "mitreVersion": "15.1"}
    ```



=== "test_usb_003"

    ```
	﻿{"eventName": "usb", "rflId": 1, "id": 1000000003, "time": "2026-12-29T10:20:05.998227+00:00", "lvl": 4, "module": "das", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 130171060000003, "product": "4357", "os_server__": false, "hostname__": "Host1", "os_release__": "11", "submodule__": "usb_watch", "class": "Net", "uuid__": "a0000001-1111-4222-8333-000000000001", "os__": "windows", "tag": "TRI_AAA_WIN", "install_date": "2026-12-29T10:18:07.418000+00:00", "vendor": "17e9", "description": "New network adapter detected: DisplayLink DisplayLink Ethernet\nDescription: UsbNcm Host Device\nManufacturer: Microsoft\nVendor name: DisplayLink", "os_version__": "10.0.26200", "domain__": "example.org", "serial": "6&1a2b3c4d&0&0001", "os_architecture__": "x86_64", "uid": "a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "appName": "EDR 1", "appType": "ENDP", "egKBName": "New USB network adapter detected", "egKBFamily": "USB", "mitreTechs": "T1052|Exfiltration Over Physical Medium", "mitreTacs": "TA0010|Exfiltration", "mitreVersion": "15.1"}
    ```



=== "test_vulnerability_001"

    ```
	﻿{"eventName": "criticalVuln", "rflId": 1, "id": 1000000006, "time": "2026-12-28T12:29:21.769357+00:00", "lvl": 9, "module": "adt", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 211202000000004, "reportHash": "68b329da9893e34099c7d8ad5cb9c940", "name": "[Vulnerability] Windows - Java development kit 1.8, Java runtime environment 1.8 (CVE-2016-3610)", "reportName": "local audit a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "pluginID": "132201020001234", "product": "Endpoint", "appName": "EDR 1", "appType": "ENDP", "egKBName": "Critical vulnerability found", "egKBFamily": "Vulnerability Scan"}
    ```



=== "test_vulnerability_002"

    ```
	﻿{"eventName": "highVuln", "rflId": 1, "id": 1000000007, "time": "2026-12-28T12:29:21.861502+00:00", "lvl": 7, "module": "adt", "ipSrc": "192.0.2.1", "ipDst": "198.51.100.1", "egKBId": 211202000000003, "reportHash": "68b329da9893e34099c7d8ad5cb9c940", "name": "[Vulnerability] Windows - Java development kit 1.6, Java development kit 1.7, Java development kit 1.8, Java runtime environment 1.6, Java runtime environment 1.7, Java runtime environment 1.8 (CVE-2017-10102)", "reportName": "local audit a0000001-1111-4222-8333-000000000001;windows;Host1;example.org", "pluginID": "132201020002941", "product": "Endpoint", "appName": "EDR 1", "appType": "ENDP", "egKBName": "High vulnerability found", "egKBFamily": "Vulnerability Scan"}
    ```



