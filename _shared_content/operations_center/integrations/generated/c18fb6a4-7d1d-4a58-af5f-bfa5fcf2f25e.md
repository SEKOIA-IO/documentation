
### Event Categories


The following table lists the data source offered by this integration.

| Data Source | Description                          |
| ----------- | ------------------------------------ |
| `Application logs` | BlackNoise reports the adversarial actions it executes, whether they exposed the target, and whether the defensive stack detected them |





In details, the following table denotes the type of events produced by this integration.

| Name | Values |
| ---- | ------ |
| Kind | `alert`, `enrichment`, `event` |
| Category | `intrusion_detection`, `threat` |
| Type | `indicator`, `info` |




### Transformed Events Samples after Ingestion { data-search-exclude }

This section demonstrates how the raw logs will be transformed by our parsers. It shows the extracted fields that will be available for use in the [built-in detection rules](/xdr/features/detect/rules_catalog.md) and hunting activities in the [events page](/xdr/features/investigate/events.md). Understanding these transformations is essential for analysts to create effective detection mechanisms with [custom detection rules](/xdr/features/detect/sigma.md) and to leverage the full potential of the collected data.

=== "test_ioc_file_001.json"

    ```json
	
    {
        "message": "{\"id\": \"77525735-7013-467e-955d-26cdb443f6e9\", \"type\": \"filename\", \"category\": \"Artifacts dropped\", \"value\": \"stage2.bin\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "filename"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "name": "stage2.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "stage2.bin",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_002.json"

    ```json
	
    {
        "message": "{\"id\": \"de20a6bf-54e0-4d63-a23f-3225bb50a78f\", \"type\": \"filename\", \"category\": \"Artifacts dropped\", \"value\": \"/tmp/blacknoise/stage2.bin\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "filename"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "name": "stage2.bin",
                    "path": "/tmp/blacknoise/stage2.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "/tmp/blacknoise/stage2.bin",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_003.json"

    ```json
	
    {
        "message": "{\"id\": \"fcca3d18-2b3d-4f43-9920-a56b5364ea3c\", \"type\": \"filename|sha256\", \"category\": \"Artifacts dropped\", \"value\": \"/tmp/blacknoise/stage2.bin|275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "filename|sha256"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "sha256": "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
                    },
                    "name": "stage2.bin",
                    "path": "/tmp/blacknoise/stage2.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "/tmp/blacknoise/stage2.bin|275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_004.json"

    ```json
	
    {
        "message": "{\"id\": \"cf893996-a549-4280-8044-926588c18862\", \"type\": \"filename|sha256\", \"category\": \"Artifacts dropped\", \"value\": \"/tmp/blacknoise/stage|2.bin|275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "filename|sha256"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "sha256": "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
                    },
                    "name": "stage|2.bin",
                    "path": "/tmp/blacknoise/stage|2.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "/tmp/blacknoise/stage|2.bin|275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_005.json"

    ```json
	
    {
        "message": "{\"id\": \"960e18ba-71ae-4265-b928-559cd856b77d\", \"type\": \"filename|sha256\", \"category\": \"Artifacts dropped\", \"value\": \"C:\\\\Windows\\\\Temp\\\\stage2.exe|6f5e5ecca297414149bd343beaf3f5adb9ff209324f5dc5ca0399b38355cc862\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "filename|sha256"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "sha256": "6f5e5ecca297414149bd343beaf3f5adb9ff209324f5dc5ca0399b38355cc862"
                    },
                    "name": "stage2.exe",
                    "path": "C:\\Windows\\Temp\\stage2.exe"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "C:\\Windows\\Temp\\stage2.exe|6f5e5ecca297414149bd343beaf3f5adb9ff209324f5dc5ca0399b38355cc862",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_006.json"

    ```json
	
    {
        "message": "{\"id\": \"f00e023c-87d6-42d3-9c28-c68e0aed8375\", \"type\": \"filename|sha256\", \"category\": \"Artifacts dropped\", \"value\": \"stage2.bin|1377f7efb3ecef266ea99f4ca57479875e5966bc6485ac86a0d7d3ce1e125c41\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "filename|sha256"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "sha256": "1377f7efb3ecef266ea99f4ca57479875e5966bc6485ac86a0d7d3ce1e125c41"
                    },
                    "name": "stage2.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "stage2.bin|1377f7efb3ecef266ea99f4ca57479875e5966bc6485ac86a0d7d3ce1e125c41",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_007.json"

    ```json
	
    {
        "message": "{\"id\": \"e2f148b7-98c2-49d5-b160-12e0ad7b0d4d\", \"type\": \"download\", \"category\": \"BlackNoise\", \"value\": \"/tmp/blacknoise/payload.bin\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "BlackNoise",
                    "type": "download"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "name": "payload.bin",
                    "path": "/tmp/blacknoise/payload.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "/tmp/blacknoise/payload.bin",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_file_008.json"

    ```json
	
    {
        "message": "{\"id\": \"28c2a856-d409-4709-a99f-6fd61614cf2a\", \"type\": \"delete\", \"category\": \"BlackNoise\", \"value\": \"/tmp/blacknoise/payload.bin\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "BlackNoise",
                    "type": "delete"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "name": "payload.bin",
                    "path": "/tmp/blacknoise/payload.bin"
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "/tmp/blacknoise/payload.bin",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_hash_001.json"

    ```json
	
    {
        "message": "{\"id\": \"94a86798-4bb9-42e1-a490-86dc912e2e3e\", \"type\": \"md5\", \"category\": \"Artifacts dropped\", \"value\": \"44d88612fea8a8f36de82e1278abb02f\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "md5"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "md5": "44d88612fea8a8f36de82e1278abb02f"
                    }
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "44d88612fea8a8f36de82e1278abb02f",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_hash_002.json"

    ```json
	
    {
        "message": "{\"id\": \"62e3caa5-6bcd-4be7-8a65-9819826642fb\", \"type\": \"sha1\", \"category\": \"Artifacts dropped\", \"value\": \"3395856ce81f2b7382dee72602f798b642f14140\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "sha1"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "sha1": "3395856ce81f2b7382dee72602f798b642f14140"
                    }
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "3395856ce81f2b7382dee72602f798b642f14140",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_hash_003.json"

    ```json
	
    {
        "message": "{\"id\": \"39d0e996-24b8-4f55-9ea6-a7ac38f9b738\", \"type\": \"sha256\", \"category\": \"Artifacts dropped\", \"value\": \"275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Artifacts dropped",
                    "type": "sha256"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "file": {
                    "hash": {
                        "sha256": "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f"
                    }
                },
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f",
                "provider": "BlackNoise AEV",
                "type": "file"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_001.json"

    ```json
	
    {
        "message": "{\"id\": \"fd0d24c6-1bd5-47f6-a4cd-0004a9d32ea2\", \"type\": \"ip-src\", \"category\": \"Network activity\", \"value\": \"192.0.2.50\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "ip-src"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "ip": "192.0.2.50",
                "name": "192.0.2.50",
                "provider": "BlackNoise AEV",
                "type": "ipv4-addr"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_002.json"

    ```json
	
    {
        "message": "{\"id\": \"c5afb290-f57d-4dd1-a180-54c235a335d5\", \"type\": \"ip-dst\", \"category\": \"Network activity\", \"value\": \"198.51.100.24\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "ip-dst"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "ip": "198.51.100.24",
                "name": "198.51.100.24",
                "provider": "BlackNoise AEV",
                "type": "ipv4-addr"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_003.json"

    ```json
	
    {
        "message": "{\"id\": \"b92d281c-e607-468c-9fbb-0aec5f5a7487\", \"type\": \"ip-dst\", \"category\": \"Network activity\", \"value\": \"2001:db8::24\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "ip-dst"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "ip": "2001:db8::24",
                "name": "2001:db8::24",
                "provider": "BlackNoise AEV",
                "type": "ipv6-addr"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_004.json"

    ```json
	
    {
        "message": "{\"id\": \"c5b8c4f0-c936-49a5-b2d5-da57a529aaf6\", \"type\": \"ip-dst\", \"category\": \"Network activity\", \"value\": \"198.51.100.0/24\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "ip-dst"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "198.51.100.0/24",
                "provider": "BlackNoise AEV"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_005.json"

    ```json
	
    {
        "message": "{\"id\": \"2cc6be48-de33-40f2-9c0d-57a007ba1fcb\", \"type\": \"domain\", \"category\": \"Network activity\", \"value\": \"payload.example.com\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "domain"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "payload.example.com",
                "provider": "BlackNoise AEV",
                "type": "domain-name",
                "url": {
                    "domain": "payload.example.com"
                }
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_006.json"

    ```json
	
    {
        "message": "{\"id\": \"daf0a6a4-8a32-4f0f-b83b-bdb50723777c\", \"type\": \"hostname\", \"category\": \"Network activity\", \"value\": \"dc01.test.local\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "hostname"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "dc01.test.local",
                "provider": "BlackNoise AEV",
                "type": "domain-name",
                "url": {
                    "domain": "dc01.test.local"
                }
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_007.json"

    ```json
	
    {
        "message": "{\"id\": \"f0df0254-8d33-40bd-8671-7bf13590ea90\", \"type\": \"url\", \"category\": \"Network activity\", \"value\": \"https://payload.example.com/stage2.bin\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "url"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "https://payload.example.com/stage2.bin",
                "provider": "BlackNoise AEV",
                "type": "url",
                "url": {
                    "full": "https://payload.example.com/stage2.bin"
                }
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_network_008.json"

    ```json
	
    {
        "message": "{\"id\": \"f1cfb261-dc39-492a-b96d-9b28327d9a35\", \"type\": \"mac-address\", \"category\": \"Network activity\", \"value\": \"02-00-00-AA-BB-CC\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "mac_address": "02:00:00:AA:BB:CC",
                    "type": "mac-address"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "02-00-00-AA-BB-CC",
                "provider": "BlackNoise AEV",
                "type": "mac-addr"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_other_001.json"

    ```json
	
    {
        "message": "{\"id\": \"697b22ef-60e1-435b-91a4-9202bd132f2a\", \"type\": \"command\", \"category\": \"BlackNoise\", \"value\": \"net use \\\\\\\\dc01.test.local\\\\IPC$ /user:test\\\\UserName1\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "BlackNoise",
                    "command": "net use \\\\dc01.test.local\\IPC$ /user:test\\UserName1",
                    "type": "command"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "net use \\\\dc01.test.local\\IPC$ /user:test\\UserName1",
                "provider": "BlackNoise AEV",
                "type": "process"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_other_002.json"

    ```json
	
    {
        "message": "{\"id\": \"9d5954e1-b1a8-4035-ab57-27a248aac3ef\", \"type\": \"pattern-in-traffic\", \"category\": \"Network activity\", \"value\": \"Win32_ProcessStartup\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\", \"name\": \"Session Creation: Password Authentication\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "pattern-in-traffic"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "name": "Win32_ProcessStartup",
                "provider": "BlackNoise AEV"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_ioc_other_003.json"

    ```json
	
    {
        "message": "{\"id\": \"6c6d4a2b-02c1-4593-8319-68b08ff6dbc7\", \"type\": \"ip-dst\", \"category\": \"Network activity\", \"value\": \"198.51.100.24\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"start_time\": \"2026-01-20T18:53:40+00:00\"}",
        "event": {
            "action": "ioc",
            "category": [
                "threat"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.indicator",
            "kind": "enrichment",
            "module": "blacknoise",
            "type": [
                "indicator"
            ]
        },
        "@timestamp": "2026-01-20T18:53:40Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "ioc": {
                    "category": "Network activity",
                    "type": "ip-dst"
                }
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_LAT_N0009.030"
        },
        "threat": {
            "indicator": {
                "first_seen": "2026-01-20T18:53:40Z",
                "ip": "198.51.100.24",
                "name": "198.51.100.24",
                "provider": "BlackNoise AEV",
                "type": "ipv4-addr"
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_simulation_001.json"

    ```json
	
    {
        "message": "{\"id\": \"5559be1a-27a8-404e-b2c6-d1e6b017a026\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea\", \"target_id\": \"cf86db83-f6ed-4995-842b-deacbf11045c\", \"source\": \"192.0.2.50\", \"name\": \"Session Creation: Password Authentication\", \"event_bn_id\": \"BLCKNS_LAT_N0009.030\", \"description\": \"An attacker authenticates to a remote host using a valid password to move laterally.\", \"severity\": \"high\", \"tactic\": \"lateral_movement\", \"techniques\": [\"T1021.003\", \"T1021.004\", \"T1021.006\"], \"execution_status\": \"executed\", \"exploit_status\": \"exploited\", \"detection_status\": \"alerted\", \"execution_message\": \"Session opened on the remote host.\", \"ip_targets\": [\"192.0.2.10\"], \"start_time\": \"2026-01-20T18:53:00+00:00\", \"end_time\": \"2026-01-20T18:53:47+00:00\", \"detection_time\": \"2026-01-20T18:54:02+00:00\", \"reaction_time\": \"2026-01-20T18:58:30+00:00\", \"detection_sources\": [\"HarfangLab\", \"Sekoia\"], \"reaction_sources\": [\"HarfangLab\"], \"mtt\": {\"d\": {\"value\": 1, \"percent\": 100}, \"r\": {\"value\": 4, \"percent\": 100}}, \"system_target\": {\"id\": \"cf86db83-f6ed-4995-842b-deacbf11045c\", \"name\": \"dc01.test.local\", \"environment\": \"windows\", \"ip_address\": \"192.0.2.10\"}, \"recommendations\": {\"sigma_rule\": \"title: Remote Session Creation\\nstatus: stable\", \"suricata_rule\": null}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_LAT_N0009.030",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T18:53:47Z",
            "kind": "alert",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "Session opened on the remote host.",
            "severity": 3,
            "start": "2026-01-20T18:53:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T18:53:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_sources": [
                    "HarfangLab",
                    "Sekoia"
                ],
                "detection_status": "alerted",
                "detection_time": "2026-01-20T18:54:02.000000Z",
                "execution_status": "executed",
                "exploit_status": "exploited",
                "ip_targets": [
                    "192.0.2.10"
                ],
                "reaction_sources": [
                    "HarfangLab"
                ],
                "reaction_time": "2026-01-20T18:58:30.000000Z",
                "recommendations": {
                    "sigma_rule": "title: Remote Session Creation\nstatus: stable"
                },
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "cf86db83-f6ed-4995-842b-deacbf11045c",
                "time_to_detect_minutes": 1,
                "time_to_respond_minutes": 4
            }
        },
        "destination": {
            "address": "192.0.2.10",
            "ip": "192.0.2.10"
        },
        "host": {
            "hostname": "dc01.test.local",
            "ip": "192.0.2.10",
            "name": "dc01.test.local",
            "os": {
                "type": "windows"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "dc01.test.local"
            ],
            "ip": [
                "192.0.2.10",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker authenticates to a remote host using a valid password to move laterally.",
            "id": "BLCKNS_LAT_N0009.030",
            "name": "Session Creation: Password Authentication"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0008",
                "name": "Lateral Movement"
            },
            "technique": {
                "id": [
                    "T1021"
                ],
                "subtechnique": {
                    "id": [
                        "T1021.003",
                        "T1021.004",
                        "T1021.006"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_4c6b6f7a-5abe-45f1-928f-1f27bda2dfea"
        }
    }
    	
	```


=== "test_simulation_002.json"

    ```json
	
    {
        "message": "{\"id\": \"385d774a-fc28-429f-a7fa-2e24bbd87610\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_10140a78-e8ff-4255-ba79-bbf7c2161f8f\", \"target_id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"source\": \"192.0.2.50\", \"name\": \"Unsecured Credentials: Bash History\", \"event_bn_id\": \"BLCKNS_CRA_M0009.001\", \"description\": \"An attacker searches the shell history for credentials left in clear text.\", \"severity\": \"low\", \"tactic\": \"credential_access\", \"techniques\": [\"T1552.003\"], \"execution_status\": \"executed\", \"exploit_status\": \"contained\", \"detection_status\": \"logged\", \"execution_message\": \"Access to the history file was denied.\", \"ip_targets\": [\"192.0.2.11\"], \"start_time\": \"2026-01-20T19:10:00+00:00\", \"end_time\": \"2026-01-20T19:10:12+00:00\", \"detection_time\": \"2026-01-20T19:10:20+00:00\", \"detection_sources\": [\"Wazuh\"], \"system_target\": {\"id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"name\": \"web01.test.local\", \"environment\": \"linux\", \"ip_address\": \"192.0.2.11\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_CRA_M0009.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:10:12Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "Access to the history file was denied.",
            "severity": 1,
            "start": "2026-01-20T19:10:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:10:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_sources": [
                    "Wazuh"
                ],
                "detection_status": "logged",
                "detection_time": "2026-01-20T19:10:20.000000Z",
                "execution_status": "executed",
                "exploit_status": "contained",
                "ip_targets": [
                    "192.0.2.11"
                ],
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e37b8892-1a9b-4a57-b285-5a09c75d9090"
            }
        },
        "destination": {
            "address": "192.0.2.11",
            "ip": "192.0.2.11"
        },
        "host": {
            "hostname": "web01.test.local",
            "ip": "192.0.2.11",
            "name": "web01.test.local",
            "os": {
                "type": "linux"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "web01.test.local"
            ],
            "ip": [
                "192.0.2.11",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker searches the shell history for credentials left in clear text.",
            "id": "BLCKNS_CRA_M0009.001",
            "name": "Unsecured Credentials: Bash History"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0006",
                "name": "Credential Access"
            },
            "technique": {
                "id": [
                    "T1552"
                ],
                "subtechnique": {
                    "id": [
                        "T1552.003"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_10140a78-e8ff-4255-ba79-bbf7c2161f8f"
        }
    }
    	
	```


=== "test_simulation_003.json"

    ```json
	
    {
        "message": "{\"id\": \"b5db4353-96ae-44fc-a9eb-619be89841d2\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_a89b3ea0-0d00-4c7e-83fd-78f066702fa5\", \"target_id\": \"eeb005da-eddf-44e9-94d2-cf33eb876ef6\", \"source\": \"192.0.2.50\", \"name\": \"Unsecured Credentials: Keychain\", \"event_bn_id\": \"BLCKNS_CRA_M0011.001\", \"description\": \"An attacker extracts credentials stored in the system keychain.\", \"severity\": \"high\", \"tactic\": \"credential_access\", \"techniques\": [\"T1555.001\"], \"execution_status\": \"executed\", \"exploit_status\": \"exploited\", \"detection_status\": \"undetected\", \"execution_message\": \"Keychain contents extracted.\", \"ip_targets\": [\"192.0.2.12\"], \"start_time\": \"2026-01-20T19:20:00+00:00\", \"end_time\": \"2026-01-20T19:20:40+00:00\", \"system_target\": {\"id\": \"eeb005da-eddf-44e9-94d2-cf33eb876ef6\", \"name\": \"laptop01.test.local\", \"environment\": \"macos\", \"ip_address\": \"192.0.2.12\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_CRA_M0011.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:20:40Z",
            "kind": "alert",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "Keychain contents extracted.",
            "severity": 3,
            "start": "2026-01-20T19:20:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:20:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "undetected",
                "execution_status": "executed",
                "exploit_status": "exploited",
                "ip_targets": [
                    "192.0.2.12"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "eeb005da-eddf-44e9-94d2-cf33eb876ef6"
            }
        },
        "destination": {
            "address": "192.0.2.12",
            "ip": "192.0.2.12"
        },
        "host": {
            "hostname": "laptop01.test.local",
            "ip": "192.0.2.12",
            "name": "laptop01.test.local",
            "os": {
                "type": "macos"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "laptop01.test.local"
            ],
            "ip": [
                "192.0.2.12",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker extracts credentials stored in the system keychain.",
            "id": "BLCKNS_CRA_M0011.001",
            "name": "Unsecured Credentials: Keychain"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0006",
                "name": "Credential Access"
            },
            "technique": {
                "id": [
                    "T1555"
                ],
                "subtechnique": {
                    "id": [
                        "T1555.001"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_a89b3ea0-0d00-4c7e-83fd-78f066702fa5"
        }
    }
    	
	```


=== "test_simulation_004.json"

    ```json
	
    {
        "message": "{\"id\": \"277ac402-5382-43e6-84ad-25ee56c0135a\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_82a43f39-6f54-45ed-a849-ae9eb3ff390a\", \"target_id\": \"e268a649-425e-4088-8f04-023cbccf4d53\", \"source\": \"192.0.2.50\", \"name\": \"Pass the Hash\", \"event_bn_id\": \"BLCKNS_LAT_N0010.001\", \"description\": \"An attacker reuses a captured NTLM hash to authenticate without the password.\", \"severity\": \"high\", \"tactic\": \"lateral_movement\", \"techniques\": [\"T1550.002\"], \"execution_status\": \"executed_without_secrets\", \"exploit_status\": \"contained\", \"detection_status\": \"unqualified\", \"execution_message\": \"No credential available for this target.\", \"ip_targets\": [\"192.0.2.15\"], \"start_time\": \"2026-01-20T20:30:00+00:00\", \"end_time\": \"2026-01-20T20:30:05+00:00\", \"system_target\": {\"id\": \"e268a649-425e-4088-8f04-023cbccf4d53\", \"name\": \"srv01.test.local\", \"environment\": \"windows\", \"ip_address\": \"192.0.2.15\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_LAT_N0010.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T20:30:05Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "No credential available for this target.",
            "severity": 3,
            "start": "2026-01-20T20:30:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:30:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unqualified",
                "execution_status": "executed_without_secrets",
                "exploit_status": "contained",
                "ip_targets": [
                    "192.0.2.15"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e268a649-425e-4088-8f04-023cbccf4d53"
            }
        },
        "destination": {
            "address": "192.0.2.15",
            "ip": "192.0.2.15"
        },
        "host": {
            "hostname": "srv01.test.local",
            "ip": "192.0.2.15",
            "name": "srv01.test.local",
            "os": {
                "type": "windows"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "srv01.test.local"
            ],
            "ip": [
                "192.0.2.15",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker reuses a captured NTLM hash to authenticate without the password.",
            "id": "BLCKNS_LAT_N0010.001",
            "name": "Pass the Hash"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0008",
                "name": "Lateral Movement"
            },
            "technique": {
                "id": [
                    "T1550"
                ],
                "subtechnique": {
                    "id": [
                        "T1550.002"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_82a43f39-6f54-45ed-a849-ae9eb3ff390a"
        }
    }
    	
	```


=== "test_simulation_005.json"

    ```json
	
    {
        "message": "{\"id\": \"5330093f-eb09-4cdf-8ee1-326844910305\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_92e20e94-592b-419b-8b9d-905135fd0af6\", \"target_id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"source\": \"192.0.2.50\", \"name\": \"Remote System Discovery\", \"event_bn_id\": \"BLCKNS_DIS_N0004.001\", \"description\": \"An attacker lists the hosts reachable from a compromised machine.\", \"severity\": \"low\", \"tactic\": \"discovery\", \"techniques\": [\"T1018\"], \"execution_status\": \"executed\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"undetected\", \"execution_message\": \"4 hosts found.\", \"ip_targets\": [\"192.0.2.11\"], \"start_time\": \"2026-01-20T20:40:00+00:00\", \"end_time\": \"2026-01-20T20:40:21+00:00\", \"system_target\": {\"id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"name\": \"web01.test.local\", \"environment\": \"linux\", \"ip_address\": \"192.0.2.11\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_N0004.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T20:40:21Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "4 hosts found.",
            "severity": 1,
            "start": "2026-01-20T20:40:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:40:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "undetected",
                "execution_status": "executed",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.11"
                ],
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e37b8892-1a9b-4a57-b285-5a09c75d9090"
            }
        },
        "destination": {
            "address": "192.0.2.11",
            "ip": "192.0.2.11"
        },
        "host": {
            "hostname": "web01.test.local",
            "ip": "192.0.2.11",
            "name": "web01.test.local",
            "os": {
                "type": "linux"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "web01.test.local"
            ],
            "ip": [
                "192.0.2.11",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker lists the hosts reachable from a compromised machine.",
            "id": "BLCKNS_DIS_N0004.001",
            "name": "Remote System Discovery"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0007",
                "name": "Discovery"
            },
            "technique": {
                "id": [
                    "T1018"
                ]
            }
        },
        "trace": {
            "id": "c_92e20e94-592b-419b-8b9d-905135fd0af6"
        }
    }
    	
	```


=== "test_simulation_006.json"

    ```json
	
    {
        "message": "{\"id\": \"d4057fbc-e3b9-4162-8f53-191907d16525\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_7d27ff4a-1a39-4a26-a3b6-ccaf44906b2f\", \"target_id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"source\": \"192.0.2.50\", \"name\": \"System Network Configuration Discovery\", \"event_bn_id\": \"BLCKNS_DIS_N0005.001\", \"description\": \"An attacker reads the network configuration of a compromised machine.\", \"severity\": \"low\", \"tactic\": \"discovery\", \"techniques\": [\"T1016\"], \"execution_status\": \"executed\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"alerted\", \"execution_message\": \"Network configuration collected.\", \"ip_targets\": [\"192.0.2.11\"], \"start_time\": \"2026-01-20T20:50:00+00:00\", \"end_time\": \"2026-01-20T20:50:09+00:00\", \"detection_time\": \"2026-01-20T20:52:30+00:00\", \"detection_sources\": [\"Wazuh\"], \"system_target\": {\"id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"name\": \"web01.test.local\", \"environment\": \"linux\", \"ip_address\": \"192.0.2.11\"}, \"mtt\": {\"d\": {\"value\": 2, \"percent\": 100}}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_N0005.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T20:50:09Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "Network configuration collected.",
            "severity": 1,
            "start": "2026-01-20T20:50:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:50:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_sources": [
                    "Wazuh"
                ],
                "detection_status": "alerted",
                "detection_time": "2026-01-20T20:52:30.000000Z",
                "execution_status": "executed",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.11"
                ],
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e37b8892-1a9b-4a57-b285-5a09c75d9090",
                "time_to_detect_minutes": 2
            }
        },
        "destination": {
            "address": "192.0.2.11",
            "ip": "192.0.2.11"
        },
        "host": {
            "hostname": "web01.test.local",
            "ip": "192.0.2.11",
            "name": "web01.test.local",
            "os": {
                "type": "linux"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "web01.test.local"
            ],
            "ip": [
                "192.0.2.11",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker reads the network configuration of a compromised machine.",
            "id": "BLCKNS_DIS_N0005.001",
            "name": "System Network Configuration Discovery"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0007",
                "name": "Discovery"
            },
            "technique": {
                "id": [
                    "T1016"
                ]
            }
        },
        "trace": {
            "id": "c_7d27ff4a-1a39-4a26-a3b6-ccaf44906b2f"
        }
    }
    	
	```


=== "test_simulation_007.json"

    ```json
	
    {
        "message": "{\"id\": \"058b1619-6eee-410d-8d65-b042dedd7509\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_e4471121-26f0-4b86-9b73-8f63c029257c\", \"target_id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"source\": \"192.0.2.50\", \"name\": \"Unsecured Credentials: Bash History\", \"event_bn_id\": \"BLCKNS_CRA_M0009.001\", \"description\": \"An attacker searches the shell history for credentials left in clear text.\", \"severity\": \"low\", \"tactic\": \"credential_access\", \"techniques\": [\"T1552.003\"], \"execution_status\": \"processing\", \"exploit_status\": \"contained\", \"detection_status\": \"unqualified\", \"execution_message\": null, \"ip_targets\": [\"192.0.2.11\"], \"start_time\": \"2026-01-20T19:10:00+00:00\", \"end_time\": \"2026-01-20T19:10:12+00:00\", \"system_target\": {\"id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"name\": \"web01.test.local\", \"environment\": \"linux\", \"ip_address\": \"192.0.2.11\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_CRA_M0009.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:10:12Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "severity": 1,
            "start": "2026-01-20T19:10:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:10:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unqualified",
                "execution_status": "processing",
                "exploit_status": "contained",
                "ip_targets": [
                    "192.0.2.11"
                ],
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e37b8892-1a9b-4a57-b285-5a09c75d9090"
            }
        },
        "destination": {
            "address": "192.0.2.11",
            "ip": "192.0.2.11"
        },
        "host": {
            "hostname": "web01.test.local",
            "ip": "192.0.2.11",
            "name": "web01.test.local",
            "os": {
                "type": "linux"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "web01.test.local"
            ],
            "ip": [
                "192.0.2.11",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker searches the shell history for credentials left in clear text.",
            "id": "BLCKNS_CRA_M0009.001",
            "name": "Unsecured Credentials: Bash History"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0006",
                "name": "Credential Access"
            },
            "technique": {
                "id": [
                    "T1552"
                ],
                "subtechnique": {
                    "id": [
                        "T1552.003"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_e4471121-26f0-4b86-9b73-8f63c029257c"
        }
    }
    	
	```


=== "test_simulation_008.json"

    ```json
	
    {
        "message": "{\"id\": \"b0397315-46dc-417c-af96-c5310c9f9b0c\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_88a3979f-db7f-4723-92e6-a9d7ed00607b\", \"target_id\": \"c0d241b8-4cd6-46fc-ba8c-195088547a31\", \"source\": \"192.0.2.50\", \"name\": \"Cloud Infrastructure Discovery\", \"event_bn_id\": \"BLCKNS_DIS_C0001.001\", \"description\": \"An attacker enumerates the resources of a cloud account.\", \"severity\": \"low\", \"tactic\": \"discovery\", \"techniques\": [\"T1580\"], \"execution_status\": \"executed\", \"exploit_status\": \"exploited\", \"detection_status\": \"unqualified\", \"execution_message\": \"Resource enumeration completed.\", \"ip_targets\": [], \"start_time\": \"2026-01-20T19:30:00+00:00\", \"end_time\": \"2026-01-20T19:31:15+00:00\", \"cloud_target\": {\"id\": \"c0d241b8-4cd6-46fc-ba8c-195088547a31\", \"name\": \"demo\", \"environment\": \"aws\", \"region\": \"eu-west-3\", \"domain_name\": \"test.local\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_C0001.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:31:15Z",
            "kind": "alert",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "Resource enumeration completed.",
            "severity": 1,
            "start": "2026-01-20T19:30:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:30:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "cloud_domain_name": "test.local",
                "detection_status": "unqualified",
                "execution_status": "executed",
                "exploit_status": "exploited",
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "c0d241b8-4cd6-46fc-ba8c-195088547a31"
            }
        },
        "cloud": {
            "account": {
                "name": "demo"
            },
            "provider": "aws",
            "region": "eu-west-3"
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker enumerates the resources of a cloud account.",
            "id": "BLCKNS_DIS_C0001.001",
            "name": "Cloud Infrastructure Discovery"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0007",
                "name": "Discovery"
            },
            "technique": {
                "id": [
                    "T1580"
                ]
            }
        },
        "trace": {
            "id": "c_88a3979f-db7f-4723-92e6-a9d7ed00607b"
        }
    }
    	
	```


=== "test_simulation_009.json"

    ```json
	
    {
        "message": "{\"id\": \"56b74e22-c458-4b0b-8b9c-4990834968b2\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_6ebbfd2b-9364-486f-b9b0-f71e25a91050\", \"target_id\": \"5d74ce2b-4c44-475a-b3b3-eab208a808ce\", \"source\": \"192.0.2.50\", \"name\": \"Cloud Account Discovery\", \"event_bn_id\": \"BLCKNS_DIS_C0002.001\", \"description\": \"An attacker lists the accounts of a cloud tenant.\", \"severity\": \"low\", \"tactic\": \"discovery\", \"techniques\": [\"T1087.004\"], \"execution_status\": \"executed_warning\", \"exploit_status\": \"contained\", \"detection_status\": \"alerted\", \"execution_message\": \"Partial enumeration, throttled by the provider.\", \"ip_targets\": [], \"start_time\": \"2026-01-20T19:40:00+00:00\", \"end_time\": \"2026-01-20T19:41:00+00:00\", \"detection_time\": \"2026-01-20T19:41:10+00:00\", \"detection_sources\": [\"Microsoft Defender\"], \"cloud_target\": {\"id\": \"5d74ce2b-4c44-475a-b3b3-eab208a808ce\", \"name\": \"test\", \"environment\": \"azure\", \"region\": \"francecentral\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_C0002.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:41:00Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "Partial enumeration, throttled by the provider.",
            "severity": 1,
            "start": "2026-01-20T19:40:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:40:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_sources": [
                    "Microsoft Defender"
                ],
                "detection_status": "alerted",
                "detection_time": "2026-01-20T19:41:10.000000Z",
                "execution_status": "executed_warning",
                "exploit_status": "contained",
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "5d74ce2b-4c44-475a-b3b3-eab208a808ce"
            }
        },
        "cloud": {
            "account": {
                "name": "test"
            },
            "provider": "azure",
            "region": "francecentral"
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker lists the accounts of a cloud tenant.",
            "id": "BLCKNS_DIS_C0002.001",
            "name": "Cloud Account Discovery"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0007",
                "name": "Discovery"
            },
            "technique": {
                "id": [
                    "T1087"
                ],
                "subtechnique": {
                    "id": [
                        "T1087.004"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_6ebbfd2b-9364-486f-b9b0-f71e25a91050"
        }
    }
    	
	```


=== "test_simulation_010.json"

    ```json
	
    {
        "message": "{\"id\": \"17febcd4-97f5-4b17-8996-1aa0a29ae537\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_67e8f8ae-6fbe-46c5-b859-fcb8450522e2\", \"target_id\": \"d4ac5a66-e2fd-4077-8c9b-d6fdae9f9a9b\", \"source\": \"192.0.2.50\", \"name\": \"Network Service Scanning\", \"event_bn_id\": \"BLCKNS_DIS_N0001.001\", \"description\": \"An attacker enumerates the services exposed on a network range.\", \"severity\": \"low\", \"tactic\": \"reconnaissance\", \"techniques\": [\"T1046\"], \"execution_status\": \"executed\", \"exploit_status\": \"exploited\", \"detection_status\": \"logged\", \"execution_message\": \"11 open ports found.\", \"ip_targets\": [\"192.0.2.10\", \"192.0.2.11\", \"192.0.2.12\"], \"start_time\": \"2026-01-20T20:20:00+00:00\", \"end_time\": \"2026-01-20T20:22:44+00:00\", \"detection_sources\": [\"GateWatcher\"], \"attack_vector\": {\"id\": \"e1141478-34f5-42ed-8a40-2b4e1bfade80\", \"name\": \"Simulation appliance\", \"type\": \"virtual\", \"ip\": \"192.0.2.50\", \"time_offset_in_seconds\": null}, \"recommendations\": {\"sigma_rule\": null, \"suricata_rule\": \"alert tcp any any -> any any (msg:\\\"Port scan\\\"; sid:1;)\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_N0001.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T20:22:44Z",
            "kind": "alert",
            "module": "blacknoise",
            "outcome": "success",
            "reason": "11 open ports found.",
            "severity": 1,
            "start": "2026-01-20T20:20:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:20:00Z",
        "blacknoise": {
            "aev": {
                "attack_vector": {
                    "type": "virtual"
                },
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_sources": [
                    "GateWatcher"
                ],
                "detection_status": "logged",
                "execution_status": "executed",
                "exploit_status": "exploited",
                "ip_targets": [
                    "192.0.2.10",
                    "192.0.2.11",
                    "192.0.2.12"
                ],
                "recommendations": {
                    "suricata_rule": "alert tcp any any -> any any (msg:\"Port scan\"; sid:1;)"
                },
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "d4ac5a66-e2fd-4077-8c9b-d6fdae9f9a9b"
            }
        },
        "observer": {
            "ip": "192.0.2.50",
            "name": "Simulation appliance",
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker enumerates the services exposed on a network range.",
            "id": "BLCKNS_DIS_N0001.001",
            "name": "Network Service Scanning"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0043",
                "name": "Reconnaissance"
            },
            "technique": {
                "id": [
                    "T1046"
                ]
            }
        },
        "trace": {
            "id": "c_67e8f8ae-6fbe-46c5-b859-fcb8450522e2"
        }
    }
    	
	```


=== "test_simulation_011.json"

    ```json
	
    {
        "message": "{\"id\": \"91ad820a-79e1-4fa4-b40c-5940cc51bdab\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_d0d1bdd0-24a1-4c42-a25e-b0b873a45d8a\", \"target_id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"source\": \"192.0.2.50\", \"name\": \"Unsecured Credentials: Bash History\", \"event_bn_id\": \"BLCKNS_CRA_M0009.001\", \"description\": \"An attacker searches the shell history for credentials left in clear text.\", \"severity\": \"low\", \"tactic\": \"stealth\", \"techniques\": [\"T1552.003\"], \"execution_status\": \"executed\", \"exploit_status\": \"contained\", \"detection_status\": \"logged\", \"ip_targets\": [\"192.0.2.11\"], \"start_time\": \"2026-01-20T19:10:00+00:00\", \"end_time\": \"2026-01-20T19:10:12+00:00\", \"system_target\": {\"id\": \"e37b8892-1a9b-4a57-b285-5a09c75d9090\", \"name\": \"web01.test.local\", \"environment\": \"linux\", \"ip_address\": \"192.0.2.11\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_CRA_M0009.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:10:12Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "severity": 1,
            "start": "2026-01-20T19:10:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:10:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "logged",
                "execution_status": "executed",
                "exploit_status": "contained",
                "ip_targets": [
                    "192.0.2.11"
                ],
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e37b8892-1a9b-4a57-b285-5a09c75d9090"
            }
        },
        "destination": {
            "address": "192.0.2.11",
            "ip": "192.0.2.11"
        },
        "host": {
            "hostname": "web01.test.local",
            "ip": "192.0.2.11",
            "name": "web01.test.local",
            "os": {
                "type": "linux"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "web01.test.local"
            ],
            "ip": [
                "192.0.2.11",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker searches the shell history for credentials left in clear text.",
            "id": "BLCKNS_CRA_M0009.001",
            "name": "Unsecured Credentials: Bash History"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "name": "Stealth"
            },
            "technique": {
                "id": [
                    "T1552"
                ],
                "subtechnique": {
                    "id": [
                        "T1552.003"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_d0d1bdd0-24a1-4c42-a25e-b0b873a45d8a"
        }
    }
    	
	```


=== "test_simulation_012.json"

    ```json
	
    {
        "message": "{\"id\": \"b8165723-9b59-4dae-ba98-438c53593bad\", \"event_bn_id\": \"BLCKNS_DIS_N0002.001\", \"name\": \"Network Share Discovery\", \"execution_status\": \"executed\", \"start_time\": \"2026-01-20T21:10:00+00:00\"}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_N0002.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "start": "2026-01-20T21:10:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T21:10:00Z",
        "blacknoise": {
            "aev": {
                "execution_status": "executed"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_DIS_N0002.001",
            "name": "Network Share Discovery"
        }
    }
    	
	```


=== "test_simulation_013.json"

    ```json
	
    {
        "message": "{\"id\": \"7e7af8c0-1eb7-476e-bdb0-086dedd24e45\", \"event_bn_id\": \"BLCKNS_DIS_N0003.001\", \"name\": \"System Owner Discovery\", \"description\": null, \"severity\": \"low\", \"tactic\": \"discovery\", \"techniques\": [], \"execution_status\": \"executed\", \"exploit_status\": \"not_applicable\", \"detection_status\": null, \"execution_message\": null, \"campaign_id\": null, \"campaign_name\": null, \"simulation_id\": null, \"execution_id\": \"c_49e1856c-0aa2-4be9-807b-0c77f74ad891\", \"target_id\": \"0b30bfad-ec04-4176-90be-a6e264ceb83a\", \"source\": null, \"ip_targets\": [], \"start_time\": \"2026-01-20T21:20:00+00:00\", \"end_time\": null, \"stop_time\": null, \"detection_time\": null, \"reaction_time\": null, \"detection_sources\": [], \"reaction_sources\": [], \"time_offset_in_seconds\": null, \"system_target\": null, \"cloud_target\": null, \"attack_vector\": null, \"recommendations\": null, \"mtt\": {}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DIS_N0003.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "success",
            "severity": 1,
            "start": "2026-01-20T21:20:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T21:20:00Z",
        "blacknoise": {
            "aev": {
                "execution_status": "executed",
                "exploit_status": "not_applicable",
                "severity": "low",
                "target_id": "0b30bfad-ec04-4176-90be-a6e264ceb83a"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "rule": {
            "id": "BLCKNS_DIS_N0003.001",
            "name": "System Owner Discovery"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0007",
                "name": "Discovery"
            }
        },
        "trace": {
            "id": "c_49e1856c-0aa2-4be9-807b-0c77f74ad891"
        }
    }
    	
	```


=== "test_simulation_not_executed_001.json"

    ```json
	
    {
        "message": "{\"id\": \"224cdb21-a2bb-4d6a-adcf-b43f5b6e46e4\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_6c01d94a-3aaf-48e8-9391-832cc4b3684f\", \"target_id\": \"5337e01c-f69e-41a2-a5b7-52dea5a19e48\", \"source\": \"192.0.2.50\", \"name\": \"Kerberoasting\", \"event_bn_id\": \"BLCKNS_CRA_W0001.001\", \"description\": \"An attacker requests service tickets to crack them offline.\", \"severity\": \"high\", \"tactic\": \"credential_access\", \"techniques\": [\"T1558.003\"], \"execution_status\": \"waiting\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"ip_targets\": [\"192.0.2.10\"], \"start_time\": \"2026-01-20T20:40:00+00:00\"}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_CRA_W0001.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "unknown",
            "severity": 3,
            "start": "2026-01-20T20:40:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:40:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "waiting",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.10"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "5337e01c-f69e-41a2-a5b7-52dea5a19e48"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker requests service tickets to crack them offline.",
            "id": "BLCKNS_CRA_W0001.001",
            "name": "Kerberoasting"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0006",
                "name": "Credential Access"
            },
            "technique": {
                "id": [
                    "T1558"
                ],
                "subtechnique": {
                    "id": [
                        "T1558.003"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_6c01d94a-3aaf-48e8-9391-832cc4b3684f"
        }
    }
    	
	```


=== "test_simulation_not_executed_002.json"

    ```json
	
    {
        "message": "{\"id\": \"baf0642f-cd51-4eba-920c-1f53c0d692df\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_5c3633f0-dbbf-4896-9d18-9ceae9741455\", \"target_id\": \"f9ca5db7-949a-4318-a8ef-68d188b898eb\", \"source\": \"192.0.2.50\", \"name\": \"Process Injection\", \"event_bn_id\": \"BLCKNS_DEF_W0004.001\", \"description\": \"An attacker injects code into a running process to evade detection.\", \"severity\": \"high\", \"tactic\": \"defense_evasion\", \"techniques\": [\"T1055.002\"], \"execution_status\": \"in_progress\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"ip_targets\": [\"192.0.2.16\"], \"start_time\": \"2026-01-20T20:50:00+00:00\"}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_DEF_W0004.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "unknown",
            "severity": 3,
            "start": "2026-01-20T20:50:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:50:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "in_progress",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.16"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "f9ca5db7-949a-4318-a8ef-68d188b898eb"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker injects code into a running process to evade detection.",
            "id": "BLCKNS_DEF_W0004.001",
            "name": "Process Injection"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0005",
                "name": "Defense Evasion"
            },
            "technique": {
                "id": [
                    "T1055"
                ],
                "subtechnique": {
                    "id": [
                        "T1055.002"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_5c3633f0-dbbf-4896-9d18-9ceae9741455"
        }
    }
    	
	```


=== "test_simulation_not_executed_003.json"

    ```json
	
    {
        "message": "{\"id\": \"3bce7e90-0a7f-43be-ad2b-5e5505aec2ff\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_c7dc952f-2842-4712-b6f4-2feff4c11d1d\", \"target_id\": \"40c3a236-3e65-477a-ab90-aab3d98c6ccc\", \"source\": \"192.0.2.50\", \"name\": \"Data Exfiltration Over HTTPS\", \"event_bn_id\": \"BLCKNS_EXF_N0003.001\", \"description\": \"An attacker exfiltrates collected data over an encrypted channel.\", \"severity\": \"high\", \"tactic\": \"exfiltration\", \"techniques\": [\"T1048.002\"], \"execution_status\": \"canceled\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"execution_message\": \"Cancelled by the operator.\", \"ip_targets\": [\"192.0.2.14\"], \"start_time\": \"2026-01-20T20:00:00+00:00\", \"stop_time\": \"2026-01-20T20:00:30+00:00\", \"time_offset_in_seconds\": 120}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_EXF_N0003.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "unknown",
            "reason": "Cancelled by the operator.",
            "severity": 3,
            "start": "2026-01-20T20:00:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:00:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "canceled",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.14"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "stop_time": "2026-01-20T20:00:30.000000Z",
                "target_id": "40c3a236-3e65-477a-ab90-aab3d98c6ccc",
                "time_offset_in_seconds": 120
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker exfiltrates collected data over an encrypted channel.",
            "id": "BLCKNS_EXF_N0003.001",
            "name": "Data Exfiltration Over HTTPS"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0010",
                "name": "Exfiltration"
            },
            "technique": {
                "id": [
                    "T1048"
                ],
                "subtechnique": {
                    "id": [
                        "T1048.002"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_c7dc952f-2842-4712-b6f4-2feff4c11d1d"
        }
    }
    	
	```


=== "test_simulation_not_executed_004.json"

    ```json
	
    {
        "message": "{\"id\": \"382bc6c7-cd9f-4687-98e5-8981ad2a5930\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_8130dd51-3f7d-49f4-a4bc-a351ed7f8bdc\", \"target_id\": \"e37dedaf-92b4-45fa-9098-a53efe71c04d\", \"source\": \"192.0.2.50\", \"name\": \"Data Encrypted for Impact\", \"event_bn_id\": \"BLCKNS_IMP_W0001.001\", \"description\": \"An attacker encrypts files to disrupt access to them.\", \"severity\": \"high\", \"tactic\": \"impact\", \"techniques\": [\"T1486\"], \"execution_status\": \"unexecuted\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"ip_targets\": [], \"start_time\": \"2026-01-20T21:00:00+00:00\"}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_IMP_W0001.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "unknown",
            "severity": 3,
            "start": "2026-01-20T21:00:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T21:00:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "unexecuted",
                "exploit_status": "not_applicable",
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "e37dedaf-92b4-45fa-9098-a53efe71c04d"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker encrypts files to disrupt access to them.",
            "id": "BLCKNS_IMP_W0001.001",
            "name": "Data Encrypted for Impact"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0040",
                "name": "Impact"
            },
            "technique": {
                "id": [
                    "T1486"
                ]
            }
        },
        "trace": {
            "id": "c_8130dd51-3f7d-49f4-a4bc-a351ed7f8bdc"
        }
    }
    	
	```


=== "test_simulation_not_executed_005.json"

    ```json
	
    {
        "message": "{\"id\": \"68857c20-3288-416b-9912-e256b1c663b1\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_9fd44bd9-083e-4775-938c-ea28cd22d817\", \"target_id\": \"f7fb26bf-b1ee-40f6-a70d-bff004dd92b2\", \"source\": \"192.0.2.50\", \"name\": \"Registry Run Keys Persistence\", \"event_bn_id\": \"BLCKNS_PER_W0001.001\", \"description\": \"An attacker adds a registry run key to survive a reboot.\", \"severity\": \"low\", \"tactic\": \"persistence\", \"techniques\": [\"T1547.001\"], \"execution_status\": \"out_of_scope\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"ip_targets\": [], \"start_time\": \"2026-01-20T20:10:00+00:00\"}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_PER_W0001.001",
            "dataset": "blacknoise.simulation",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "unknown",
            "severity": 1,
            "start": "2026-01-20T20:10:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T20:10:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "out_of_scope",
                "exploit_status": "not_applicable",
                "severity": "low",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "f7fb26bf-b1ee-40f6-a70d-bff004dd92b2"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "ip": [
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker adds a registry run key to survive a reboot.",
            "id": "BLCKNS_PER_W0001.001",
            "name": "Registry Run Keys Persistence"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0003",
                "name": "Persistence"
            },
            "technique": {
                "id": [
                    "T1547"
                ],
                "subtechnique": {
                    "id": [
                        "T1547.001"
                    ]
                }
            }
        },
        "trace": {
            "id": "c_9fd44bd9-083e-4775-938c-ea28cd22d817"
        }
    }
    	
	```


=== "test_simulation_not_executed_006.json"

    ```json
	
    {
        "message": "{\"id\": \"71d9a58a-dd38-4d4a-821a-d121f8c43d74\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_74cc63e2-ebfe-4502-ba5d-3a7bbb24f663\", \"target_id\": \"db287fcb-b6b6-48d9-a0e4-4e9736a03979\", \"source\": \"192.0.2.50\", \"name\": \"Zerologon Authentication Bypass\", \"event_bn_id\": \"BLCKNS_PRI_N0002.001\", \"description\": \"An attacker exploits CVE-2020-1472 to authenticate as a domain controller.\", \"severity\": \"high\", \"tactic\": \"privilege_escalation\", \"techniques\": [\"T1068\"], \"execution_status\": \"error\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"execution_message\": \"Cannot reach SMB to retrieve the target hostname.\", \"ip_targets\": [\"192.0.2.13\"], \"start_time\": \"2026-01-20T19:50:00+00:00\", \"end_time\": \"2026-01-20T19:50:08+00:00\", \"system_target\": {\"id\": \"db287fcb-b6b6-48d9-a0e4-4e9736a03979\", \"name\": \"dc02.test.local\", \"environment\": \"windows\", \"ip_address\": \"192.0.2.13\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_PRI_N0002.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:50:08Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "failure",
            "reason": "Cannot reach SMB to retrieve the target hostname.",
            "severity": 3,
            "start": "2026-01-20T19:50:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:50:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "error",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.13"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "db287fcb-b6b6-48d9-a0e4-4e9736a03979"
            }
        },
        "destination": {
            "address": "192.0.2.13",
            "ip": "192.0.2.13"
        },
        "host": {
            "hostname": "dc02.test.local",
            "ip": "192.0.2.13",
            "name": "dc02.test.local",
            "os": {
                "type": "windows"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "dc02.test.local"
            ],
            "ip": [
                "192.0.2.13",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker exploits CVE-2020-1472 to authenticate as a domain controller.",
            "id": "BLCKNS_PRI_N0002.001",
            "name": "Zerologon Authentication Bypass"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0004",
                "name": "Privilege Escalation"
            },
            "technique": {
                "id": [
                    "T1068"
                ]
            }
        },
        "trace": {
            "id": "c_74cc63e2-ebfe-4502-ba5d-3a7bbb24f663"
        }
    }
    	
	```


=== "test_simulation_not_executed_007.json"

    ```json
	
    {
        "message": "{\"id\": \"9da610b0-f59e-4b2a-93a2-52b9bfa84f61\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_47901026-392b-4d36-8384-d9adcab5109a\", \"target_id\": \"db287fcb-b6b6-48d9-a0e4-4e9736a03979\", \"source\": \"192.0.2.50\", \"name\": \"Zerologon Authentication Bypass\", \"event_bn_id\": \"BLCKNS_PRI_N0002.001\", \"description\": \"An attacker exploits CVE-2020-1472 to authenticate as a domain controller.\", \"severity\": \"high\", \"tactic\": \"privilege_escalation\", \"techniques\": [\"T1068\"], \"execution_status\": \"error\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"ip_targets\": [\"192.0.2.13\"], \"start_time\": \"2026-01-20T19:50:00+00:00\", \"end_time\": \"2026-01-20T19:50:08+00:00\", \"system_target\": {\"id\": \"db287fcb-b6b6-48d9-a0e4-4e9736a03979\", \"name\": \"dc02.test.local\", \"environment\": \"windows\", \"ip_address\": \"192.0.2.13\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_PRI_N0002.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:50:08Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "failure",
            "severity": 3,
            "start": "2026-01-20T19:50:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:50:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "error",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.13"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "db287fcb-b6b6-48d9-a0e4-4e9736a03979"
            }
        },
        "destination": {
            "address": "192.0.2.13",
            "ip": "192.0.2.13"
        },
        "host": {
            "hostname": "dc02.test.local",
            "ip": "192.0.2.13",
            "name": "dc02.test.local",
            "os": {
                "type": "windows"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "dc02.test.local"
            ],
            "ip": [
                "192.0.2.13",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker exploits CVE-2020-1472 to authenticate as a domain controller.",
            "id": "BLCKNS_PRI_N0002.001",
            "name": "Zerologon Authentication Bypass"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "tactic": {
                "id": "TA0004",
                "name": "Privilege Escalation"
            },
            "technique": {
                "id": [
                    "T1068"
                ]
            }
        },
        "trace": {
            "id": "c_47901026-392b-4d36-8384-d9adcab5109a"
        }
    }
    	
	```


=== "test_simulation_not_executed_008.json"

    ```json
	
    {
        "message": "{\"id\": \"7c98ead1-c1e3-4310-9c78-930d6118d642\", \"campaign_id\": \"3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80\", \"campaign_name\": \"Quarterly assessment\", \"simulation_id\": \"b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81\", \"execution_id\": \"c_bbe685d4-7ae3-4964-87fe-b69a7914d628\", \"target_id\": \"db287fcb-b6b6-48d9-a0e4-4e9736a03979\", \"source\": \"192.0.2.50\", \"name\": \"Zerologon Authentication Bypass\", \"event_bn_id\": \"BLCKNS_PRI_N0002.001\", \"description\": \"An attacker exploits CVE-2020-1472 to authenticate as a domain controller.\", \"severity\": \"high\", \"tactic\": null, \"techniques\": [\"T1068\"], \"execution_status\": \"error\", \"exploit_status\": \"not_applicable\", \"detection_status\": \"unexecuted\", \"execution_message\": \"Cannot reach SMB to retrieve the target hostname.\", \"ip_targets\": [\"192.0.2.13\"], \"start_time\": \"2026-01-20T19:50:00+00:00\", \"end_time\": \"2026-01-20T19:50:08+00:00\", \"system_target\": {\"id\": \"db287fcb-b6b6-48d9-a0e4-4e9736a03979\", \"name\": \"dc02.test.local\", \"environment\": \"windows\", \"ip_address\": \"192.0.2.13\"}}",
        "event": {
            "action": "simulation_event",
            "category": [
                "intrusion_detection"
            ],
            "code": "BLCKNS_PRI_N0002.001",
            "dataset": "blacknoise.simulation",
            "end": "2026-01-20T19:50:08Z",
            "kind": "event",
            "module": "blacknoise",
            "outcome": "failure",
            "reason": "Cannot reach SMB to retrieve the target hostname.",
            "severity": 3,
            "start": "2026-01-20T19:50:00Z",
            "type": [
                "info"
            ]
        },
        "@timestamp": "2026-01-20T19:50:00Z",
        "blacknoise": {
            "aev": {
                "campaign_id": "3c59dc04-8e88-4b53-9a4f-2b1c5d6e7f80",
                "campaign_name": "Quarterly assessment",
                "detection_status": "unexecuted",
                "execution_status": "error",
                "exploit_status": "not_applicable",
                "ip_targets": [
                    "192.0.2.13"
                ],
                "severity": "high",
                "simulation_id": "b6d767d2-f8ed-4d51-9f2a-3c4b5a6d7e81",
                "target_id": "db287fcb-b6b6-48d9-a0e4-4e9736a03979"
            }
        },
        "destination": {
            "address": "192.0.2.13",
            "ip": "192.0.2.13"
        },
        "host": {
            "hostname": "dc02.test.local",
            "ip": "192.0.2.13",
            "name": "dc02.test.local",
            "os": {
                "type": "windows"
            }
        },
        "observer": {
            "product": "BlackNoise AEV",
            "type": "sensor",
            "vendor": "Erium"
        },
        "related": {
            "hosts": [
                "dc02.test.local"
            ],
            "ip": [
                "192.0.2.13",
                "192.0.2.50"
            ]
        },
        "rule": {
            "description": "An attacker exploits CVE-2020-1472 to authenticate as a domain controller.",
            "id": "BLCKNS_PRI_N0002.001",
            "name": "Zerologon Authentication Bypass"
        },
        "source": {
            "address": "192.0.2.50",
            "ip": "192.0.2.50"
        },
        "threat": {
            "framework": "MITRE ATT&CK",
            "technique": {
                "id": [
                    "T1068"
                ]
            }
        },
        "trace": {
            "id": "c_bbe685d4-7ae3-4964-87fe-b69a7914d628"
        }
    }
    	
	```





### Extracted Fields

The following table lists the fields that are extracted, normalized under the ECS format, analyzed and indexed by the parser. It should be noted that infered fields are not listed.

| Name | Type | Description                |
| ---- | ---- | ---------------------------|
|`@timestamp` | `date` | Date/time when the event originated. |
|`blacknoise.aev.attack_vector.type` | `keyword` | Nature of the attack vector, one of physical, virtual or simulation. |
|`blacknoise.aev.campaign_id` | `keyword` | Identifier of the campaign the simulation belongs to. Groups every simulation run of an engagement. Published alongside blacknoise.aev.campaign_name, which names the same campaign. |
|`blacknoise.aev.campaign_name` | `keyword` | Name of the campaign the simulation belongs to, as it reads in the BlackNoise console. |
|`blacknoise.aev.cloud_domain_name` | `keyword` | Domain name of the targeted cloud environment. |
|`blacknoise.aev.detection_sources` | `array` | Names of the security products that reported the simulated attack, as shown in the BlackNoise console (e.g. HarfangLab, Wazuh), as a list. |
|`blacknoise.aev.detection_status` | `keyword` | Whether the defensive stack saw the simulated attack: alerted (an alert was raised), logged (logs were collected but no alert was raised), undetected (the security products were queried and hold no trace of it), unqualified (the run is over and its detection results have not been qualified yet) or unexecuted (the simulation did not run, so there was nothing to detect). |
|`blacknoise.aev.detection_time` | `date` | Moment the simulated attack was detected. Combined with event.start it gives the time to detect. |
|`blacknoise.aev.execution_status` | `keyword` | Lifecycle state of the run, one of waiting, in_progress, processing, out_of_scope, error, canceled, unexecuted, executed, executed_warning or executed_without_secrets. |
|`blacknoise.aev.exploit_status` | `keyword` | Whether the target fell to the simulated attack, one of exploited, contained or not_applicable. Distinct from event.outcome, which only reports whether the simulation ran. |
|`blacknoise.aev.ioc.category` | `keyword` | MISP category of the indicator, as reported by the product. BlackNoise uses Network activity, Artifacts dropped and its own BlackNoise category. |
|`blacknoise.aev.ioc.command` | `keyword` | Command the simulation executed, reported as an indicator. MISP type `command`, which has no ECS equivalent. |
|`blacknoise.aev.ioc.mac_address` | `keyword` | Hardware address reported as an indicator. Sekoia has no threat.indicator.mac field, so it is kept here. |
|`blacknoise.aev.ioc.type` | `keyword` | MISP type of the indicator, kept verbatim. Types url, domain, hostname, ip-src, ip-dst, filename, filename|sha256, md5, sha1, sha256, download and delete are mapped to threat.indicator.* fields. Types command and mac-address have no ECS field and are kept in blacknoise.aev.ioc.command and blacknoise.aev.ioc.mac_address. Any other MISP type (e.g. pattern-in-traffic) is only kept here and in threat.indicator.name. |
|`blacknoise.aev.ip_targets` | `array` | IPv4 or IPv6 addresses the simulation was aimed at, as a list. Empty lists are not kept. |
|`blacknoise.aev.reaction_sources` | `array` | Names of the security products that reacted to the simulated attack, as shown in the BlackNoise console (e.g. HarfangLab), as a list. |
|`blacknoise.aev.reaction_time` | `date` | Moment the simulated attack was reacted upon. Combined with blacknoise.aev.detection_time it gives the time to respond. |
|`blacknoise.aev.recommendations.sigma_rule` | `text` | Sigma rule (YAML document) BlackNoise recommends to detect the simulated technique. |
|`blacknoise.aev.recommendations.suricata_rule` | `text` | Suricata rule (one rule line) BlackNoise recommends to detect the simulated technique. |
|`blacknoise.aev.severity` | `keyword` | Severity of the simulated technique as defined in the BlackNoise catalog, either low or high. |
|`blacknoise.aev.simulation_id` | `keyword` | Identifier of the simulation the run belongs to. Groups the runs of one simulation inside a campaign. |
|`blacknoise.aev.stop_time` | `date` | Moment the run was stopped, when it did not reach its natural end. |
|`blacknoise.aev.target_id` | `keyword` | Identifier of the targeted asset in the BlackNoise inventory. The asset is named by host.name for a system and by cloud.account.name for a cloud environment. |
|`blacknoise.aev.time_offset_in_seconds` | `long` | Clock drift, in seconds, of the attack vector that ran the simulation, snapshotted when the run started and computed as the platform clock minus the vector clock. A positive value means the vector clock was behind, a negative value that it was ahead. The platform time of a timestamp reported by the vector is obtained by adding this offset to it. |
|`blacknoise.aev.time_to_detect_minutes` | `long` | Whole minutes between the start of the simulation and its detection, the metric commonly reported as MTTD. Only present when the defensive stack raised an alert, and floored to the minute, so a detection under a minute reads as 0. |
|`blacknoise.aev.time_to_respond_minutes` | `long` | Whole minutes between the detection of the simulation and the reaction to it, the metric commonly reported as MTTR. Measured from the detection, not from the start of the simulation. Only present when the defensive stack raised an alert. |
|`cloud.account.name` | `keyword` | The cloud account name. |
|`cloud.provider` | `keyword` | Name of the cloud provider. |
|`cloud.region` | `keyword` | Region in which this host, resource, or service is located. |
|`destination.ip` | `ip` | IP address of the destination. |
|`event.action` | `keyword` | The action captured by the event. |
|`event.category` | `keyword` | Event category. The second categorization field in the hierarchy. |
|`event.code` | `keyword` | Identification code for this event. |
|`event.dataset` | `keyword` | Name of the dataset. |
|`event.end` | `date` | event.end contains the date when the event ended or when the activity was last observed. |
|`event.kind` | `keyword` | The kind of the event. The highest categorization field in the hierarchy. |
|`event.module` | `keyword` | Name of the module this data is coming from. |
|`event.reason` | `keyword` | Reason why this event happened, according to the source |
|`event.start` | `date` | event.start contains the date when the event started or when the activity was first observed. |
|`event.type` | `keyword` | Event type. The third categorization field in the hierarchy. |
|`host.hostname` | `keyword` | Hostname of the host. |
|`host.ip` | `ip` | Host ip addresses. |
|`host.name` | `keyword` | Name of the host. |
|`host.os.type` | `keyword` | Which commercial OS family (one of: linux, macos, unix or windows). |
|`observer.ip` | `ip` | IP addresses of the observer. |
|`observer.name` | `keyword` | Custom name of the observer. |
|`observer.product` | `keyword` | The product name of the observer. |
|`observer.type` | `keyword` | The type of the observer the data is coming from. |
|`observer.vendor` | `keyword` | Vendor name of the observer. |
|`rule.description` | `keyword` | Rule description |
|`rule.id` | `keyword` | Rule ID |
|`rule.name` | `keyword` | Rule name |
|`source.ip` | `ip` | IP address of the source. |
|`threat.framework` | `keyword` | Threat classification framework. |
|`threat.indicator.file.hash.md5` | `keyword` | MD5 hash. |
|`threat.indicator.file.hash.sha1` | `keyword` | SHA1 hash. |
|`threat.indicator.file.hash.sha256` | `keyword` | SHA256 hash. |
|`threat.indicator.file.name` | `keyword` | Name of the file including the extension, without the directory. |
|`threat.indicator.file.path` | `keyword` | Full path to the file, including the file name. |
|`threat.indicator.first_seen` | `date` | Date/time indicator was first reported. |
|`threat.indicator.ip` | `ip` | Indicator IP address |
|`threat.indicator.provider` | `keyword` | Indicator provider |
|`threat.indicator.type` | `keyword` | Type of indicator |
|`threat.indicator.url.domain` | `keyword` | Domain of the url. |
|`threat.indicator.url.full` | `wildcard` | Full unparsed URL. |
|`threat.tactic.name` | `keyword` | Threat tactic. |
|`threat.technique.id` | `keyword` | Threat technique id. |
|`threat.technique.subtechnique.id` | `keyword` | Threat subtechnique id. |
|`trace.id` | `keyword` | Unique identifier of the trace. |



For more information on the Intake Format, please find the code of the Parser, Smart Descriptions, and Supported Events [here](https://github.com/SEKOIA-IO/intake-formats/tree/main/BlackNoise/blacknoise-aev).