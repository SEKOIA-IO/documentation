
### Raw Events Samples { data-search-exclude }

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


=== "test_authentication_001"


    ```json
	{
        "id": "alert://priv:identity:00000:1764338400900:66666666-7777-8888-9999-aaaaaaaaaaaa",
        "attack_technique_ids": [
            "T1110.003"
        ],
        "status": "OPEN",
        "sensor_types": [
            "AZURE_AD"
        ],
        "combined_username": "john.doe@example.com",
        "threat_score": 3.1,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Password spray from an unusual location",
            "description": "Multiple accounts failed to authenticate from the same external IP address.",
            "severity": 0.3,
            "confidence": 0.5,
            "creator": {
                "detector": {
                    "detector_id": "app:detect:identity",
                    "detector_name": "Identity Threat Detection",
                    "version": "2.0.3"
                },
                "rule": {
                    "rule_id": "c3d4e5f6-a7b8-4c9d-8e0f-2a3b4c5d6e7f",
                    "version": "2"
                }
            },
            "created_at": "2026-11-28T14:00:00.900Z",
            "inserted_at": "2026-11-28T14:00:02.100Z",
            "first_seen_at": "2026-11-28T13:42:10.000Z"
        },
        "entities": {
            "entities": [
                "ipAddress:198.51.100.77",
                "userName:john.doe@example.com",
                "authDomain:example.com"
            ]
        },
        "source_entities": [
            {
                "id": "ip:198.51.100.77",
                "perspective": "SOURCE",
                "identifiers": [
                    "ipAddress:198.51.100.77"
                ],
                "display_name": "198.51.100.77",
                "subtype": "ipAddress",
                "properties": {
                    "__typename": "EntityIpAddress",
                    "ip_address": "198.51.100.77",
                    "ip_address_type": "IPV4",
                    "ip_classification": "PUBLIC",
                    "ip_geo_country_code": "US",
                    "ip_geo_city_name": "Seattle"
                }
            }
        ],
        "target_entities": [
            {
                "id": "user:john.doe@example.com",
                "perspective": "TARGET",
                "identifiers": [
                    "userName:john.doe@example.com"
                ],
                "display_name": "john.doe@example.com",
                "subtype": "user",
                "properties": {
                    "__typename": "EntityUser",
                    "user_id": "12345678-1234-1234-1234-123456789012",
                    "user_name": "john.doe@example.com",
                    "domain_name": "example.com",
                    "auth_domain": "example.com",
                    "user_is_admin": false
                }
            },
            {
                "id": "authDomain:example.com",
                "perspective": "TARGET",
                "identifiers": [
                    "authDomain:example.com"
                ],
                "display_name": "example.com",
                "subtype": "authDomain",
                "properties": {
                    "__typename": "EntityAuthDomain",
                    "auth_domain": "example.com"
                }
            }
        ],
        "event_ids": [
            {
                "id": "event://priv:auth:00000:1764337330000:77777777-8888-9999-aaaa-bbbbbbbbbbbb"
            },
            {
                "id": "event://priv:auth:00000:1764338390000:88888888-9999-aaaa-bbbb-cccccccccccc"
            }
        ],
        "events_metadata": {
            "total_events": 42
        },
        "enrichment_details": [
            {
                "geo_ip": {
                    "ip_address": "198.51.100.77",
                    "country_code_iso": "US",
                    "asn": 64501,
                    "latitude": 47.61,
                    "longitude": -122.33
                }
            },
            {
                "mitre_attack_info": {
                    "technique_id": "T1110.003",
                    "technique": "Password Spraying",
                    "tactics": [
                        "Credential Access"
                    ],
                    "url": "https://attack.mitre.org/techniques/T1110/003/"
                }
            }
        ]
    }
    ```



=== "test_cloud_001"


    ```json
	{
        "id": "alert://priv:example:00000:1764238600000:bbbbbbbb-cccc-dddd-eeee-ffffffffffff",
        "status": "OPEN",
        "sensor_types": [
            "CLOUD"
        ],
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Anomalous cloud API activity",
            "description": "An unusual sequence of cloud API calls was observed.",
            "severity": 0.5,
            "confidence": 0.4,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Cloud"
                },
                "rule": {
                    "rule_id": "11111111-1111-1111-1111-111111111111"
                }
            },
            "created_at": "2026-11-27T11:00:00.000Z",
            "inserted_at": "2026-11-27T11:00:02.000Z"
        },
        "threat_score": 3.1
    }
    ```



=== "test_cloud_002"


    ```json
	{
        "id": "alert://priv:example:00000:1764238700000:cccccccc-dddd-eeee-ffff-000000000000",
        "status": "OPEN",
        "sensor_types": [
            "CLOUD"
        ],
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Anomalous cloud API activity",
            "description": "An unusual sequence of cloud API calls was observed.",
            "severity": 0.5,
            "confidence": 0.4,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Cloud"
                },
                "rule": {
                    "rule_id": "11111111-1111-1111-1111-111111111111"
                }
            },
            "inserted_at": "2026-11-27T11:05:02.000Z"
        }
    }
    ```



=== "test_cloud_003"


    ```json
	{
        "id": "alert://priv:example:00000:1764238800000:dddddddd-eeee-ffff-0000-111111111111",
        "status": "OPEN",
        "sensor_types": [
            "CLOUD"
        ],
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Anomalous cloud API activity",
            "description": "An unusual sequence of cloud API calls was observed.",
            "severity": 0.5,
            "confidence": 0.4,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Cloud"
                },
                "rule": {
                    "rule_id": "11111111-1111-1111-1111-111111111111"
                }
            },
            "created_at": null,
            "inserted_at": "2026-11-27T11:06:40.000Z"
        }
    }
    ```



=== "test_email_001"


    ```json
	{
        "id": "alert://priv:email:00000:1764273600000:dddddddd-eeee-ffff-0000-111111111111",
        "attack_technique_ids": [
            "T1566.001"
        ],
        "status": "OPEN",
        "sensor_types": [
            "EMAIL"
        ],
        "combined_username": "jane.smith@example.com",
        "threat_score": 8.0,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Malicious attachment delivered",
            "description": "An email with a known malicious attachment was delivered to a mailbox.",
            "severity": 0.800000011920929,
            "confidence": 0.95,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Email Detections"
                },
                "rule": {
                    "rule_id": "a8b9c0d1-e2f3-4a4b-9c5d-7e8f901a2b3c"
                }
            },
            "created_at": "2026-11-27T20:00:00.000Z"
        },
        "source_entities": [
            {
                "id": "email:attacker@example.org",
                "perspective": "SOURCE",
                "identifiers": [
                    "emailAddress:attacker@example.org"
                ],
                "display_name": "attacker@example.org",
                "subtype": "emailAddress",
                "properties": {
                    "__typename": "EntityEmailAddress",
                    "email_address": "attacker@example.org"
                }
            }
        ],
        "target_entities": [
            {
                "id": "email:jane.smith@example.com",
                "perspective": "TARGET",
                "identifiers": [
                    "emailAddress:jane.smith@example.com"
                ],
                "display_name": "jane.smith@example.com",
                "subtype": "emailAddress",
                "properties": {
                    "__typename": "EntityEmailAddress",
                    "email_address": "jane.smith@example.com"
                }
            },
            {
                "id": "hash:5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a",
                "perspective": "TARGET",
                "identifiers": [
                    "fileHash:5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a"
                ],
                "display_name": "5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a",
                "subtype": "fileHash",
                "properties": {
                    "__typename": "EntityFileHash",
                    "hash_type": "SHA256",
                    "hash_value": "5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a5d4c3b2a1f0e9d8c7b6a5f4e3d2c1b0a"
                }
            }
        ]
    }
    ```



=== "test_endpoint_001"


    ```json
	{
        "id": "alert://priv:example:00000:1764238530123:aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
        "attack_technique_ids": [
            "T1059.001"
        ],
        "status": "OPEN",
        "sensor_types": [
            "ENDPOINT"
        ],
        "combined_username": "jdoe",
        "threat_score": 6.2,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Suspicious PowerShell command line",
            "description": "PowerShell was started with an encoded command.",
            "severity": 0.6,
            "confidence": 0.8,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint"
                },
                "rule": {
                    "rule_id": "00000000-0000-0000-0000-000000000000"
                }
            },
            "created_at": "2026-11-27T10:15:30.123Z",
            "inserted_at": "2026-11-27T10:15:32.456Z",
            "first_seen_at": "2026-11-27T10:15:29.000Z"
        },
        "entities": {
            "entities": [
                "hostName:HOST01",
                "userName:jdoe",
                "ipAddress:192.0.2.10"
            ]
        },
        "event_ids": [
            {
                "id": "event://priv:process:00000:1764238529000:ffffffff-0000-1111-2222-333333333333"
            }
        ]
    }
    ```



=== "test_endpoint_002"


    ```json
	{
        "id": "alert://priv:endpoint:00000:1764324912345:11111111-2222-3333-4444-555555555555",
        "group_key": [
            "0f1e2d3c4b5a69788796a5b4c3d2e1f0"
        ],
        "attack_technique_ids": [
            "T1003.001"
        ],
        "suppressed": false,
        "is_mdr": false,
        "status": "OPEN",
        "tags": [
            "credential-access"
        ],
        "sensor_types": [
            "ENDPOINT"
        ],
        "combined_username": "EXAMPLE\\john.doe",
        "threat_score": 9.1,
        "threat_score_v2": 8.7,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "LSASS memory access by an unsigned process",
            "full_title": "LSASS memory access by an unsigned process on HOST42",
            "description": "An unsigned process opened the memory of lsass.exe, which may indicate credential dumping.",
            "severity": 0.95,
            "confidence": 0.9,
            "creator": {
                "detector": {
                    "detector_id": "app:detect:sophos-endpoint",
                    "detector_name": "Sophos Endpoint Detections",
                    "version": "3.4.1"
                },
                "rule": {
                    "rule_id": "a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d",
                    "version": "7"
                }
            },
            "engine": {
                "name": "detection-engine",
                "version": "2.12.0"
            },
            "severity_updated_at": "2026-11-28T10:15:12.345Z",
            "began_at": "2026-11-28T10:14:58.000Z",
            "ended_at": "2026-11-28T10:15:01.500Z",
            "created_at": "2026-11-28T10:15:12.345Z",
            "inserted_at": "2026-11-28T10:15:13.010Z",
            "updated_at": "2026-11-28T10:15:13.010Z",
            "first_seen_at": "2026-11-28T10:14:58.000Z"
        },
        "alerting_rules": [
            {
                "id": "a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d",
                "version": "7"
            }
        ],
        "entities": {
            "entities": [
                "hostName:HOST42",
                "hostId:7c9e6679-7425-40de-944b-e07fc1f90ae7",
                "userName:EXAMPLE\\john.doe",
                "processName:dumper.exe",
                "fileHash:4f3c1a2b9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a"
            ],
            "relationships": [
                {
                    "from_entity": "hostName:HOST42",
                    "to_entity": "processName:dumper.exe",
                    "relationship": "ran",
                    "type": "host_process"
                }
            ]
        },
        "key_entities": [
            {
                "entity": "hostName:HOST42",
                "label": "Host"
            },
            {
                "entity": "userName:EXAMPLE\\john.doe",
                "label": "User"
            }
        ],
        "source_entities": [
            {
                "id": "host:7c9e6679-7425-40de-944b-e07fc1f90ae7",
                "perspective": "SOURCE",
                "identifiers": [
                    "hostId:7c9e6679-7425-40de-944b-e07fc1f90ae7",
                    "hostName:HOST42"
                ],
                "display_name": "HOST42",
                "subtype": "host",
                "properties": {
                    "__typename": "EntityHost",
                    "host_id": "7c9e6679-7425-40de-944b-e07fc1f90ae7",
                    "hostname": "HOST42",
                    "hostname_fqdn": "host42.example.com",
                    "computer_name": "HOST42",
                    "mac_address": "02:00:5E:00:53:2A",
                    "os": "Windows 11 Enterprise",
                    "os_arch": "x86_64",
                    "sensor_id": "b7e2a1c4-3d5f-4e6a-8b9c-0d1e2f3a4b5c",
                    "sensor_type": "ENDPOINT"
                }
            },
            {
                "id": "user:S-1-2-3-4",
                "perspective": "SOURCE",
                "identifiers": [
                    "userName:EXAMPLE\\john.doe"
                ],
                "display_name": "EXAMPLE\\john.doe",
                "subtype": "user",
                "properties": {
                    "__typename": "EntityUser",
                    "user_id": "S-1-2-3-4",
                    "user_name": "john.doe",
                    "original_user_name": "EXAMPLE\\john.doe",
                    "domain_name": "EXAMPLE",
                    "computer_name": "HOST42",
                    "user_is_admin": true
                }
            },
            {
                "id": "process:9f8e7d6c-5b4a-4392-8170-6e5d4c3b2a19",
                "perspective": "SOURCE",
                "identifiers": [
                    "processName:dumper.exe"
                ],
                "display_name": "dumper.exe",
                "subtype": "process",
                "properties": {
                    "__typename": "EntityProcess",
                    "process_id": "6412",
                    "process_name": "dumper.exe",
                    "process_image_path": "C:\\Users\\john.doe\\AppData\\Local\\Temp\\dumper.exe",
                    "process_uuid": "9f8e7d6c-5b4a-4392-8170-6e5d4c3b2a19",
                    "process_correlation_id": "c0ffee00-1234-4abc-9def-0123456789ab",
                    "hash_md5": "0123456789abcdef0123456789abcdef",
                    "hash_sha1": "0123456789abcdef0123456789abcdef01234567",
                    "hash_sha256": "4f3c1a2b9d8e7f6a5b4c3d2e1f0a9b8c7d6e5f4a3b2c1d0e9f8a7b6c5d4e3f2a"
                }
            }
        ],
        "target_entities": [
            {
                "id": "file:C:\\Users\\john.doe\\AppData\\Local\\Temp\\lsass.dmp",
                "perspective": "TARGET",
                "identifiers": [
                    "fileName:lsass.dmp"
                ],
                "display_name": "lsass.dmp",
                "subtype": "file",
                "properties": {
                    "__typename": "EntityFile",
                    "file_name": "lsass.dmp",
                    "file_path": "C:\\Users\\john.doe\\AppData\\Local\\Temp\\lsass.dmp",
                    "file_size": "48234496",
                    "file_type": "minidump",
                    "hash_sha256": "9a8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f5a4b3c2d1e0f9a8b"
                }
            }
        ],
        "event_ids": [
            {
                "id": "event://priv:process:00000:1764324898000:22222222-3333-4444-5555-666666666666"
            },
            {
                "id": "event://priv:filemod:00000:1764324901500:33333333-4444-5555-6666-777777777777"
            }
        ],
        "events_metadata": {
            "began_at": "2026-11-28T10:14:58.000Z",
            "ended_at": "2026-11-28T10:15:01.500Z",
            "updated_at": "2026-11-28T10:15:13.010Z",
            "first_event_id": "event://priv:process:00000:1764324898000:22222222-3333-4444-5555-666666666666",
            "last_event_id": "event://priv:filemod:00000:1764324901500:33333333-4444-5555-6666-777777777777",
            "total_events": 2
        },
        "enrichment_details": [
            {
                "mitre_attack_info": {
                    "technique_id": "T1003.001",
                    "technique": "LSASS Memory",
                    "tactics": [
                        "Credential Access"
                    ],
                    "url": "https://attack.mitre.org/techniques/T1003/001/"
                }
            }
        ],
        "priority": {
            "value": 0.92,
            "prioritizer": "detection-prioritizer"
        }
    }
    ```



=== "test_endpoint_003"


    ```json
	{
        "id": "alert://priv:endpoint:00000:1764252000000:99999999-aaaa-bbbb-cccc-dddddddddddd",
        "attack_technique_ids": [
            "T1021.002"
        ],
        "status": "TRUE_POSITIVE_BENIGN",
        "resolution_reason": "Authorized penetration test",
        "sensor_types": [
            "ENDPOINT"
        ],
        "combined_username": "admin",
        "threat_score": 2.0,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Remote service creation over SMB",
            "description": "A service was created remotely through the SMB admin share.",
            "severity": 0.20000000298023224,
            "confidence": 0.6,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint Detections"
                },
                "rule": {
                    "rule_id": "d4e5f6a7-b8c9-4d0e-9f1a-3b4c5d6e7f80"
                }
            },
            "created_at": "2026-11-27T14:00:00.000Z",
            "updated_at": "2026-11-27T16:30:45.678Z"
        },
        "entities": {
            "entities": [
                "hostName:HOST02",
                "userName:admin"
            ]
        },
        "source_entities": [
            {
                "id": "host:2d1c0b9a-8f7e-4d6c-a5b4-3c2d1e0f9a8b",
                "perspective": "SOURCE",
                "identifiers": [
                    "hostName:HOST02"
                ],
                "display_name": "HOST02",
                "subtype": "host",
                "properties": {
                    "__typename": "EntityHost",
                    "host_id": "2d1c0b9a-8f7e-4d6c-a5b4-3c2d1e0f9a8b",
                    "hostname": "HOST02"
                }
            }
        ],
        "target_entities": [
            {
                "id": "service:PSEXESVC",
                "perspective": "TARGET",
                "identifiers": [
                    "serviceName:PSEXESVC"
                ],
                "display_name": "PSEXESVC",
                "subtype": "service",
                "properties": {
                    "__typename": "EntityService",
                    "service_name": "PSEXESVC"
                }
            }
        ],
        "event_ids": [
            {
                "id": "event://priv:process:00000:1764251990000:aaaaaaaa-1111-2222-3333-444444444444"
            }
        ]
    }
    ```



=== "test_endpoint_004"


    ```json
	{
        "id": "alert://priv:endpoint:00000:1764266400000:cccccccc-dddd-eeee-ffff-000000000000",
        "attack_technique_ids": [
            "T1547.001"
        ],
        "status": "OPEN",
        "sensor_types": [
            "ENDPOINT"
        ],
        "threat_score": 6.0,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Run key persistence",
            "description": "A script added a value to a Run registry key.",
            "severity": 0.6000000238418579,
            "confidence": 0.75,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint Detections"
                },
                "rule": {
                    "rule_id": "f7a8b9c0-d1e2-4f3a-8b4c-6d7e8f901a2b"
                }
            },
            "created_at": "2026-11-27T18:00:00.000Z"
        },
        "source_entities": [
            {
                "id": "host:3e2d1c0b-9a8f-4e7d-b6c5-4d3e2f1a0b9c",
                "perspective": "SOURCE",
                "identifiers": [
                    "hostName:HOST11"
                ],
                "display_name": "HOST11",
                "subtype": "host",
                "properties": {
                    "__typename": "EntityHost",
                    "host_id": "3e2d1c0b-9a8f-4e7d-b6c5-4d3e2f1a0b9c",
                    "hostname": "HOST11",
                    "os": "Windows 10 Pro"
                }
            },
            {
                "id": "script:update.ps1",
                "perspective": "SOURCE",
                "identifiers": [
                    "scriptName:update.ps1"
                ],
                "display_name": "update.ps1",
                "subtype": "script",
                "properties": {
                    "__typename": "EntityScript",
                    "script_name": "update.ps1",
                    "interpreter": "powershell.exe",
                    "hash_value": "1f2e3d4c5b6a79881f2e3d4c5b6a79881f2e3d4c5b6a79881f2e3d4c5b6a7988"
                }
            }
        ],
        "target_entities": [
            {
                "id": "registry:HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\Updater",
                "perspective": "TARGET",
                "identifiers": [
                    "registryKey:HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\Updater"
                ],
                "display_name": "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\Updater",
                "subtype": "registryKey",
                "properties": {
                    "__typename": "EntityRegistryKey",
                    "registry_path": "HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\Updater"
                }
            }
        ]
    }
    ```



=== "test_endpoint_005"


    ```json
	{
        "id": "alert://priv:endpoint:00000:1764259200000:bbbbbbbb-cccc-dddd-eeee-ffffffffffff",
        "suppressed": true,
        "status": "SUPPRESSED",
        "sensor_types": [
            "ENDPOINT"
        ],
        "threat_score": 0.0,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Rare scheduled task created",
            "severity": 0.0,
            "confidence": 0.2,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint Detections"
                },
                "rule": {
                    "rule_id": "e5f6a7b8-c9d0-4e1f-8a2b-4c5d6e7f8091"
                }
            },
            "created_at": "2026-11-27T16:00:00.000Z"
        },
        "suppression_rules": [
            {
                "id": "f6a7b8c9-d0e1-4f2a-9b3c-5d6e7f809102",
                "version": "1"
            }
        ],
        "entities": {
            "entities": [
                "hostName:HOST77",
                "ipAddress:192.0.2.77"
            ]
        },
        "target_entities": [
            {
                "id": "task:\\Microsoft\\Windows\\Example\\Updater",
                "perspective": "TARGET",
                "identifiers": [
                    "scheduledTask:\\Microsoft\\Windows\\Example\\Updater"
                ],
                "display_name": "\\Microsoft\\Windows\\Example\\Updater",
                "subtype": "scheduledTask",
                "properties": {
                    "__typename": "EntityScheduledTask",
                    "task_name": "\\Microsoft\\Windows\\Example\\Updater"
                }
            }
        ]
    }
    ```



=== "test_endpoint_006"


    ```json
	{
        "id": "alert://priv:example:00000:1764238900000:eeeeeeee-ffff-0000-1111-222222222222",
        "status": "OPEN",
        "sensor_types": [
            "ENDPOINT"
        ],
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Known malicious file hash observed",
            "severity": 0.7,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint"
                }
            },
            "created_at": "2026-11-27T11:08:20.000Z"
        },
        "source_entities": [
            {
                "id": "filehash:0",
                "perspective": "SOURCE",
                "display_name": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08",
                "properties": {
                    "__typename": "EntityFileHash",
                    "hash_type": "SHA256",
                    "hash_value": "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
                }
            }
        ],
        "target_entities": null
    }
    ```



=== "test_endpoint_007"


    ```json
	{
        "id": "alert://priv:example:00000:1764239070000:ffffffff-0000-1111-2222-333333333337",
        "status": "OPEN",
        "sensor_types": [
            "ENDPOINT"
        ],
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Known malicious file hash observed (SHA1)",
            "severity": 0.7,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint"
                }
            },
            "created_at": "2026-11-27T11:17:00.000Z"
        },
        "target_entities": [
            {
                "id": "filehash:7",
                "perspective": "TARGET",
                "display_name": "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3",
                "properties": {
                    "__typename": "EntityFileHash",
                    "hash_type": "SHA1",
                    "hash_value": "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3"
                }
            }
        ],
        "source_entities": null
    }
    ```



=== "test_endpoint_008"


    ```json
	{
        "id": "alert://priv:example:00000:1764239080000:ffffffff-0000-1111-2222-333333333338",
        "status": "OPEN",
        "sensor_types": [
            "ENDPOINT"
        ],
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Known malicious file hash observed (MD5)",
            "severity": 0.7,
            "creator": {
                "detector": {
                    "detector_name": "Sophos Endpoint"
                }
            },
            "created_at": "2026-11-27T11:18:00.000Z"
        },
        "source_entities": [
            {
                "id": "filehash:8",
                "perspective": "SOURCE",
                "display_name": "098f6bcd4621d373cade4e832627b4f6",
                "properties": {
                    "__typename": "EntityFileHash",
                    "hash_type": "MD5",
                    "hash_value": "098f6bcd4621d373cade4e832627b4f6"
                }
            }
        ],
        "target_entities": null
    }
    ```



=== "test_network_001"


    ```json
	{
        "id": "alert://priv:network:00000:1764331200500:44444444-5555-6666-7777-888888888888",
        "attack_technique_ids": [
            "T1071.001"
        ],
        "status": "OPEN",
        "sensor_types": [
            "FIREWALL"
        ],
        "threat_score": 5.4,
        "tenant": {
            "id": "00000",
            "name": "Example tenant"
        },
        "metadata": {
            "title": "Connection to a known command and control server",
            "description": "A host connected to a domain listed as command and control infrastructure.",
            "severity": 0.45,
            "confidence": 0.7,
            "creator": {
                "detector": {
                    "detector_id": "app:detect:threat-intel",
                    "detector_name": "Threat Intelligence Watchlist",
                    "version": "1.8.0"
                },
                "rule": {
                    "rule_id": "b2c3d4e5-f6a7-4b8c-9d0e-1f2a3b4c5d6e"
                }
            },
            "began_at": "2026-11-28T11:59:58.000Z",
            "ended_at": "2026-11-28T12:00:00.250Z",
            "created_at": "2026-11-28T12:00:00.500Z",
            "inserted_at": "2026-11-28T12:00:01.200Z"
        },
        "entities": {
            "entities": [
                "ipAddress:192.0.2.25",
                "ipAddress:203.0.113.50",
                "domainName:c2.example.org"
            ]
        },
        "source_entities": [
            {
                "id": "ip:192.0.2.25",
                "perspective": "SOURCE",
                "identifiers": [
                    "ipAddress:192.0.2.25"
                ],
                "display_name": "192.0.2.25",
                "subtype": "ipAddress",
                "properties": {
                    "__typename": "EntityIpAddress",
                    "ip_address": "192.0.2.25",
                    "ip_address_type": "IPV4",
                    "ip_classification": "PRIVATE",
                    "hostname": "host25.example.com",
                    "is_nat_ip": false
                }
            }
        ],
        "target_entities": [
            {
                "id": "ip:203.0.113.50",
                "perspective": "TARGET",
                "identifiers": [
                    "ipAddress:203.0.113.50"
                ],
                "display_name": "203.0.113.50",
                "subtype": "ipAddress",
                "properties": {
                    "__typename": "EntityIpAddress",
                    "ip_address": "203.0.113.50",
                    "ip_address_type": "IPV4",
                    "ip_classification": "PUBLIC",
                    "is_nat_ip": false,
                    "ip_geo_country_code": "NL",
                    "ip_geo_city_name": "Amsterdam"
                }
            },
            {
                "id": "domain:c2.example.org",
                "perspective": "TARGET",
                "identifiers": [
                    "domainName:c2.example.org"
                ],
                "display_name": "c2.example.org",
                "subtype": "domainName",
                "properties": {
                    "__typename": "EntityDomainName",
                    "domain_name": "c2.example.org"
                }
            },
            {
                "id": "url:https://c2.example.org:8443/gate.php",
                "perspective": "TARGET",
                "identifiers": [
                    "url:https://c2.example.org:8443/gate.php"
                ],
                "display_name": "https://c2.example.org:8443/gate.php",
                "subtype": "url",
                "properties": {
                    "__typename": "EntityUrl",
                    "full_url": "https://c2.example.org:8443/gate.php",
                    "uri_scheme": "https",
                    "uri_host": "c2.example.org",
                    "uri_path": "/gate.php",
                    "uri_port": "8443"
                }
            }
        ],
        "event_ids": [
            {
                "id": "event://priv:netflow:00000:1764331198000:55555555-6666-7777-8888-999999999999"
            }
        ],
        "events_metadata": {
            "total_events": 1
        },
        "enrichment_details": [
            {
                "mitre_attack_info": {
                    "technique_id": "T1071.001",
                    "technique": "Web Protocols",
                    "tactics": [
                        "Command and Control"
                    ],
                    "url": "https://attack.mitre.org/techniques/T1071/001/"
                }
            },
            {
                "geo_ip": {
                    "ip_address": "203.0.113.50",
                    "country_code_iso": "NL",
                    "asn": 64500,
                    "latitude": 52.37,
                    "longitude": 4.89
                }
            }
        ],
        "reference_details": [
            {
                "reference": {
                    "type": "url",
                    "url": "https://intel.example.com/indicators/c2.example.org",
                    "description": "Threat intelligence entry"
                }
            }
        ]
    }
    ```



