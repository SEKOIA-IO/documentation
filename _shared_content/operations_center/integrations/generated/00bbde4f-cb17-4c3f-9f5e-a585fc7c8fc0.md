
### Event Categories


The following table lists the data source offered by this integration.

| Data Source | Description                          |
| ----------- | ------------------------------------ |
| `Application logs` | Google Kubernetes Engine logs contains events from applications deployed in Google Cloud containers. |





In details, the following table denotes the type of events produced by this integration.

| Name | Values |
| ---- | ------ |
| Kind | `` |
| Category | `process` |
| Type | `change` |




### Transformed Events Samples after Ingestion { data-search-exclude }

This section demonstrates how the raw logs will be transformed by our parsers. It shows the extracted fields that will be available for use in the [built-in detection rules](/xdr/features/detect/rules_catalog.md) and hunting activities in the [events page](/xdr/features/investigate/events.md). Understanding these transformations is essential for analysts to create effective detection mechanisms with [custom detection rules](/xdr/features/detect/sigma.md) and to leverage the full potential of the collected data.

=== "gke_container_runtime2.json"

    ```json
	
    {
        "message": "{\n  \"insertId\": \"mf28fmdkt05bbyjk\",\n  \"jsonPayload\": {\n    \"_CAP_EFFECTIVE\": \"1ffffffffff\",\n    \"_BOOT_ID\": \"e61a95dc40fd44f6ba5c6bfcb18b46a2\",\n    \"_SYSTEMD_CGROUP\": \"/system.slice/containerd.service\",\n    \"_PID\": \"1478\",\n    \"_SYSTEMD_INVOCATION_ID\": \"ebd8a874b9bf4797a358a0403ec7e1e7\",\n    \"_EXE\": \"/usr/bin/containerd\",\n    \"_TRANSPORT\": \"stdout\",\n    \"_SYSTEMD_SLICE\": \"system.slice\",\n    \"MESSAGE\": \"time=\\\"2022-06-01T14:01:35.371006269Z\\\" level=info msg=\\\"StopContainer for \\\\\\\"4c2b21624d4488ea8305bec91bb58135e840ab50b779da3db19ddf87864a760e\\\\\\\" with timeout 30 (s)\\\"\",\n    \"_CMDLINE\": \"/usr/bin/containerd\",\n    \"_STREAM_ID\": \"949cd6779ed34897a1b74883881ddfe8\",\n    \"_HOSTNAME\": \"host.example.com\",\n    \"_COMM\": \"containerd\",\n    \"SYSLOG_IDENTIFIER\": \"containerd\",\n    \"_MACHINE_ID\": \"3fa273bf9f602a2286f55eac7ffa6d36\",\n    \"_GID\": \"0\",\n    \"_SYSTEMD_UNIT\": \"containerd.service\",\n    \"PRIORITY\": \"6\",\n    \"SYSLOG_FACILITY\": \"3\",\n    \"_UID\": \"0\"\n  },\n  \"resource\": {\n    \"type\": \"k8s_node\",\n    \"labels\": {\n      \"cluster_name\": \"cluster-1\",\n      \"project_id\": \"my-project\",\n      \"node_name\": \"host.example.com\",\n      \"location\": \"europe-west1-c\"\n    }\n  },\n  \"timestamp\": \"2022-06-01T14:01:35.371492Z\",\n  \"logName\": \"User1\",\n  \"receiveTimestamp\": \"2022-06-01T14:01:36.219094561Z\"\n}",
        "event": {
            "category": [
                "process"
            ],
            "reason": "StopContainer for \\\"4c2b21624d4488ea8305bec91bb58135e840ab50b779da3db19ddf87864a760e\\\" with timeout 30 (s)",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-01T14:01:35.371492Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "mf28fmdkt05bbyjk",
            "jsonPayload": {
                "MESSAGE": "time=\"2022-06-01T14:01:35.371006269Z\" level=info msg=\"StopContainer for \\\"4c2b21624d4488ea8305bec91bb58135e840ab50b779da3db19ddf87864a760e\\\" with timeout 30 (s)\"",
                "SYSLOG_IDENTIFIER": "containerd",
                "_BOOT_ID": "e61a95dc40fd44f6ba5c6bfcb18b46a2",
                "_CAP_EFFECTIVE": "1ffffffffff",
                "_COMM": "containerd",
                "_GID": 0,
                "_STREAM_ID": "949cd6779ed34897a1b74883881ddfe8",
                "_SYSTEMD_CGROUP": "/system.slice/containerd.service",
                "_SYSTEMD_INVOCATION_ID": "ebd8a874b9bf4797a358a0403ec7e1e7",
                "_SYSTEMD_SLICE": "system.slice",
                "_SYSTEMD_UNIT": "containerd.service",
                "_TRANSPORT": "stdout",
                "_UID": "0"
            },
            "logName": "User1",
            "receiveTimestamp": "2022-06-01T14:01:36.219094561Z"
        },
        "host": {
            "id": "3fa273bf9f602a2286f55eac7ffa6d36",
            "name": "host.example.com"
        },
        "log": {
            "syslog": {
                "facility": {
                    "code": 3
                },
                "priority": 6
            }
        },
        "orchestrator": {
            "cluster": {
                "name": "cluster-1"
            },
            "resource": {
                "type": "k8s_node"
            },
            "type": "kubernetes"
        },
        "process": {
            "command_line": "/usr/bin/containerd",
            "executable": "/usr/bin/containerd",
            "pid": 1478
        },
        "server": {
            "geo": {
                "name": "europe-west1-c"
            }
        }
    }
    	
	```


=== "gke_log_id_event.json"

    ```json
	
    {
        "message": "{\n  \"insertId\": \"test-insert-id-001\",\n  \"jsonPayload\": {\n    \"reportingComponent\": \"\",\n    \"reason\": \"Pulling\",\n    \"eventTime\": null,\n    \"reportingInstance\": \"\",\n    \"kind\": \"Event\",\n    \"message\": \"Pulling image \\\"gke.gcr.io/prometheus-to-sd:v0.11.3-gke.0\\\"\",\n    \"apiVersion\": \"v1\",\n    \"type\": \"Normal\",\n    \"source\": {\n      \"host\": \"host.example.com\",\n      \"component\": \"kubelet\"\n    },\n    \"metadata\": {\n      \"resourceVersion\": \"954\",\n      \"creationTimestamp\": \"2022-06-01T14:05:30Z\",\n      \"namespace\": \"kube-system\",\n      \"managedFields\": [\n        {\n          \"manager\": \"kubelet\",\n          \"apiVersion\": \"v1\",\n          \"fieldsV1\": {\n            \"f:message\": {},\n            \"f:involvedObject\": {},\n            \"f:lastTimestamp\": {},\n            \"f:source\": {\n              \"f:host\": {},\n              \"f:component\": {}\n            },\n            \"f:type\": {},\n            \"f:reason\": {},\n            \"f:count\": {},\n            \"f:firstTimestamp\": {}\n          },\n          \"operation\": \"Update\",\n          \"fieldsType\": \"FieldsV1\",\n          \"time\": \"2022-06-01T14:05:30Z\"\n        }\n      ],\n      \"uid\": \"33333333-3333-3333-3333-333333333333\",\n      \"name\": \"kube-dns-1111111111-aaaaa.1111111111111111\"\n    },\n    \"involvedObject\": {\n      \"resourceVersion\": \"6551\",\n      \"namespace\": \"kube-system\",\n      \"fieldPath\": \"spec.containers{prometheus-to-sd}\",\n      \"apiVersion\": \"v1\",\n      \"name\": \"kube-dns-1111111111-aaaaa\",\n      \"uid\": \"22222222-2222-2222-2222-222222222222\",\n      \"kind\": \"Pod\"\n    }\n  },\n  \"resource\": {\n    \"type\": \"k8s_pod\",\n    \"labels\": {\n      \"location\": \"europe-west1-c\",\n      \"namespace_name\": \"kube-system\",\n      \"cluster_name\": \"cluster-1\",\n      \"pod_name\": \"kube-dns-1111111111-aaaaa\",\n      \"project_id\": \"my-project\"\n    }\n  },\n  \"timestamp\": \"2022-06-01T14:05:30Z\",\n  \"severity\": \"INFO\",\n  \"logName\": \"User1\",\n  \"receiveTimestamp\": \"2022-06-01T14:05:39.683992581Z\"\n}",
        "event": {
            "action": "Pulling",
            "category": [
                "process"
            ],
            "reason": "\"Pulling image \\\"gke.gcr.io/prometheus-to-sd:v0.11.3-gke.0\\\"\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-01T14:05:30Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "test-insert-id-001",
            "jsonPayload": {
                "apiVersion": "v1",
                "involvedObject": {
                    "fieldPath": "spec.containers{prometheus-to-sd}",
                    "kind": "Pod",
                    "name": "kube-dns-1111111111-aaaaa",
                    "resourceVersion": "6551",
                    "uid": "22222222-2222-2222-2222-222222222222"
                },
                "kind": "Event",
                "metadata": {
                    "creationTimestamp": "2022-06-01T14:05:30Z",
                    "managedFields": [
                        {
                            "apiVersion": "v1",
                            "fieldsType": "FieldsV1",
                            "fieldsV1": {
                                "f:count": {},
                                "f:firstTimestamp": {},
                                "f:involvedObject": {},
                                "f:lastTimestamp": {},
                                "f:message": {},
                                "f:reason": {},
                                "f:source": {
                                    "f:component": {},
                                    "f:host": {}
                                },
                                "f:type": {}
                            },
                            "manager": "kubelet",
                            "operation": "Update",
                            "time": "2022-06-01T14:05:30Z"
                        }
                    ],
                    "name": "kube-dns-1111111111-aaaaa.1111111111111111",
                    "resourceVersion": "954",
                    "uid": "33333333-3333-3333-3333-333333333333"
                },
                "source": {
                    "component": "kubelet"
                },
                "type": "Normal"
            },
            "logName": "User1",
            "receiveTimestamp": "2022-06-01T14:05:39.683992581Z",
            "severity": "INFO"
        },
        "host": {
            "name": "host.example.com"
        },
        "orchestrator": {
            "api_version": "v1",
            "cluster": {
                "name": "cluster-1"
            },
            "namespace": "kube-system",
            "resource": {
                "name": "kube-dns-1111111111-aaaaa",
                "type": "k8s_pod"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-west1-c"
            }
        }
    }
    	
	```


=== "gke_log_id_event2.json"

    ```json
	
    {
        "message": "{\n  \"insertId\": \"test-insert-id-002\",\n  \"jsonPayload\": {\n    \"eventTime\": null,\n    \"reportingInstance\": \"\",\n    \"type\": \"Warning\",\n    \"reportingComponent\": \"\",\n    \"metadata\": {\n      \"resourceVersion\": \"960\",\n      \"name\": \"host.example.com\",\n      \"namespace\": \"kube-system\",\n      \"uid\": \"66666666-6666-6666-6666-666666666666\",\n      \"creationTimestamp\": \"2022-06-01T14:05:33Z\",\n      \"managedFields\": [\n        {\n          \"apiVersion\": \"v1\",\n          \"operation\": \"Update\",\n          \"fieldsV1\": {\n            \"f:firstTimestamp\": {},\n            \"f:involvedObject\": {},\n            \"f:reason\": {},\n            \"f:count\": {},\n            \"f:lastTimestamp\": {},\n            \"f:type\": {},\n            \"f:message\": {},\n            \"f:source\": {\n              \"f:component\": {}\n            }\n          },\n          \"manager\": \"kube-controller-manager\",\n          \"time\": \"2022-06-01T14:05:33Z\",\n          \"fieldsType\": \"FieldsV1\"\n        }\n      ]\n    },\n    \"apiVersion\": \"v1\",\n    \"kind\": \"Event\",\n    \"message\": \"Failed to update endpoint kube-system/kube-dns: Operation cannot be fulfilled on endpoints \\\"kube-dns\\\": the object has been modified; please apply your changes to the latest version and try again\",\n    \"source\": {\n      \"component\": \"endpoint-controller\"\n    },\n    \"involvedObject\": {\n      \"apiVersion\": \"v1\",\n      \"uid\": \"44444444-4444-4444-4444-444444444444\",\n      \"kind\": \"Endpoints\",\n      \"namespace\": \"kube-system\",\n      \"resourceVersion\": \"7416\",\n      \"name\": \"kube-dns\"\n    },\n    \"reason\": \"FailedToUpdateEndpoint\"\n  },\n  \"resource\": {\n    \"type\": \"k8s_cluster\",\n    \"labels\": {\n      \"cluster_name\": \"cluster-1\",\n      \"location\": \"europe-west1-c\",\n      \"project_id\": \"my-project\"\n    }\n  },\n  \"timestamp\": \"2022-06-01T14:05:33Z\",\n  \"severity\": \"WARNING\",\n  \"logName\": \"User1\",\n  \"receiveTimestamp\": \"2022-06-01T14:05:39.683992581Z\"\n}",
        "event": {
            "action": "FailedToUpdateEndpoint",
            "category": [
                "process"
            ],
            "reason": "\"Failed to update endpoint kube-system/kube-dns: Operation cannot be fulfilled on endpoints \\\"kube-dns\\\": the object has been modified; please apply your changes to the latest version and try again\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-01T14:05:33Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "test-insert-id-002",
            "jsonPayload": {
                "apiVersion": "v1",
                "involvedObject": {
                    "kind": "Endpoints",
                    "name": "kube-dns",
                    "resourceVersion": "7416",
                    "uid": "44444444-4444-4444-4444-444444444444"
                },
                "kind": "Event",
                "metadata": {
                    "creationTimestamp": "2022-06-01T14:05:33Z",
                    "managedFields": [
                        {
                            "apiVersion": "v1",
                            "fieldsType": "FieldsV1",
                            "fieldsV1": {
                                "f:count": {},
                                "f:firstTimestamp": {},
                                "f:involvedObject": {},
                                "f:lastTimestamp": {},
                                "f:message": {},
                                "f:reason": {},
                                "f:source": {
                                    "f:component": {}
                                },
                                "f:type": {}
                            },
                            "manager": "kube-controller-manager",
                            "operation": "Update",
                            "time": "2022-06-01T14:05:33Z"
                        }
                    ],
                    "name": "host.example.com",
                    "resourceVersion": "960",
                    "uid": "66666666-6666-6666-6666-666666666666"
                },
                "source": {
                    "component": "endpoint-controller"
                },
                "type": "Warning"
            },
            "logName": "User1",
            "receiveTimestamp": "2022-06-01T14:05:39.683992581Z",
            "severity": "WARNING"
        },
        "orchestrator": {
            "api_version": "v1",
            "cluster": {
                "name": "cluster-1"
            },
            "namespace": "kube-system",
            "resource": {
                "type": "k8s_cluster"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-west1-c"
            }
        }
    }
    	
	```


=== "gke_log_id_event3.json"

    ```json
	
    {
        "message": "{\n  \"insertId\": \"test-insert-id-003\",\n  \"jsonPayload\": {\n    \"involvedObject\": {\n      \"namespace\": \"kube-system\",\n      \"uid\": \"22222222-2222-2222-2222-222222222222\",\n      \"kind\": \"Pod\",\n      \"resourceVersion\": \"6551\",\n      \"fieldPath\": \"spec.containers{prometheus-to-sd}\",\n      \"apiVersion\": \"v1\",\n      \"name\": \"kube-dns-1111111111-aaaaa\"\n    },\n    \"kind\": \"Event\",\n    \"apiVersion\": \"v1\",\n    \"eventTime\": null,\n    \"reportingInstance\": \"\",\n    \"metadata\": {\n      \"managedFields\": [\n        {\n          \"time\": \"2022-06-01T14:05:32Z\",\n          \"manager\": \"kubelet\",\n          \"fieldsType\": \"FieldsV1\",\n          \"operation\": \"Update\",\n          \"apiVersion\": \"v1\",\n          \"fieldsV1\": {\n            \"f:count\": {},\n            \"f:type\": {},\n            \"f:involvedObject\": {},\n            \"f:source\": {\n              \"f:component\": {},\n              \"f:host\": {}\n            },\n            \"f:reason\": {},\n            \"f:firstTimestamp\": {},\n            \"f:message\": {},\n            \"f:lastTimestamp\": {}\n          }\n        }\n      ],\n      \"namespace\": \"kube-system\",\n      \"creationTimestamp\": \"2022-06-01T14:05:32Z\",\n      \"name\": \"kube-dns-1111111111-aaaaa.2222222222222222\",\n      \"resourceVersion\": \"959\",\n      \"uid\": \"11111111-1111-1111-1111-111111111111\"\n    },\n    \"message\": \"Created container prometheus-to-sd\",\n    \"reason\": \"Created\",\n    \"type\": \"Normal\",\n    \"source\": {\n      \"host\": \"host.example.com\",\n      \"component\": \"kubelet\"\n    },\n    \"reportingComponent\": \"\"\n  },\n  \"resource\": {\n    \"type\": \"k8s_pod\",\n    \"labels\": {\n      \"project_id\": \"my-project\",\n      \"namespace_name\": \"kube-system\",\n      \"cluster_name\": \"cluster-1\",\n      \"pod_name\": \"kube-dns-1111111111-aaaaa\",\n      \"location\": \"europe-west1-c\"\n    }\n  },\n  \"timestamp\": \"2022-06-01T14:05:32Z\",\n  \"severity\": \"INFO\",\n  \"logName\": \"User1\",\n  \"receiveTimestamp\": \"2022-06-01T14:05:39.683992581Z\"\n}",
        "event": {
            "action": "Created",
            "category": [
                "process"
            ],
            "reason": "\"Created container prometheus-to-sd\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-01T14:05:32Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "test-insert-id-003",
            "jsonPayload": {
                "apiVersion": "v1",
                "involvedObject": {
                    "fieldPath": "spec.containers{prometheus-to-sd}",
                    "kind": "Pod",
                    "name": "kube-dns-1111111111-aaaaa",
                    "resourceVersion": "6551",
                    "uid": "22222222-2222-2222-2222-222222222222"
                },
                "kind": "Event",
                "metadata": {
                    "creationTimestamp": "2022-06-01T14:05:32Z",
                    "managedFields": [
                        {
                            "apiVersion": "v1",
                            "fieldsType": "FieldsV1",
                            "fieldsV1": {
                                "f:count": {},
                                "f:firstTimestamp": {},
                                "f:involvedObject": {},
                                "f:lastTimestamp": {},
                                "f:message": {},
                                "f:reason": {},
                                "f:source": {
                                    "f:component": {},
                                    "f:host": {}
                                },
                                "f:type": {}
                            },
                            "manager": "kubelet",
                            "operation": "Update",
                            "time": "2022-06-01T14:05:32Z"
                        }
                    ],
                    "name": "kube-dns-1111111111-aaaaa.2222222222222222",
                    "resourceVersion": "959",
                    "uid": "11111111-1111-1111-1111-111111111111"
                },
                "source": {
                    "component": "kubelet"
                },
                "type": "Normal"
            },
            "logName": "User1",
            "receiveTimestamp": "2022-06-01T14:05:39.683992581Z",
            "severity": "INFO"
        },
        "host": {
            "name": "host.example.com"
        },
        "orchestrator": {
            "api_version": "v1",
            "cluster": {
                "name": "cluster-1"
            },
            "namespace": "kube-system",
            "resource": {
                "name": "kube-dns-1111111111-aaaaa",
                "type": "k8s_pod"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-west1-c"
            }
        }
    }
    	
	```


=== "gke_log_id_event_scheduled.json"

    ```json
	
    {
        "message": "{\n  \"insertId\": \"test-insert-id-001\",\n  \"jsonPayload\": {\n    \"reportingComponent\": \"default-scheduler\",\n    \"reason\": \"Scheduled\",\n    \"eventTime\": null,\n    \"reportingInstance\": \"\",\n    \"kind\": \"Event\",\n    \"message\": \"Successfully assigned kube-system/kube-dns-1111111111-aaaaa to host.example.com\",\n    \"apiVersion\": \"v1\",\n    \"type\": \"Normal\",\n    \"source\": {\n      \"component\": \"default-scheduler\"\n    },\n    \"metadata\": {\n      \"resourceVersion\": \"954\",\n      \"creationTimestamp\": \"2022-06-01T14:05:30Z\",\n      \"namespace\": \"kube-system\",\n      \"managedFields\": [\n        {\n          \"manager\": \"kubelet\",\n          \"apiVersion\": \"v1\",\n          \"fieldsV1\": {\n            \"f:message\": {},\n            \"f:involvedObject\": {},\n            \"f:lastTimestamp\": {},\n            \"f:source\": {\n              \"f:host\": {},\n              \"f:component\": {}\n            },\n            \"f:type\": {},\n            \"f:reason\": {},\n            \"f:count\": {},\n            \"f:firstTimestamp\": {}\n          },\n          \"operation\": \"Update\",\n          \"fieldsType\": \"FieldsV1\",\n          \"time\": \"2022-06-01T14:05:30Z\"\n        }\n      ],\n      \"uid\": \"33333333-3333-3333-3333-333333333333\",\n      \"name\": \"kube-dns-1111111111-aaaaa.1111111111111111\"\n    },\n    \"involvedObject\": {\n      \"resourceVersion\": \"6551\",\n      \"namespace\": \"kube-system\",\n      \"fieldPath\": \"spec.containers{prometheus-to-sd}\",\n      \"apiVersion\": \"v1\",\n      \"name\": \"kube-dns-1111111111-aaaaa\",\n      \"uid\": \"22222222-2222-2222-2222-222222222222\",\n      \"kind\": \"Pod\"\n    }\n  },\n  \"resource\": {\n    \"type\": \"k8s_pod\",\n    \"labels\": {\n      \"location\": \"europe-west1-c\",\n      \"namespace_name\": \"kube-system\",\n      \"cluster_name\": \"cluster-1\",\n      \"pod_name\": \"kube-dns-1111111111-aaaaa\",\n      \"project_id\": \"my-project\"\n    }\n  },\n  \"timestamp\": \"2022-06-01T14:05:30Z\",\n  \"severity\": \"INFO\",\n  \"logName\": \"User1\",\n  \"receiveTimestamp\": \"2022-06-01T14:05:39.683992581Z\"\n}",
        "event": {
            "action": "Scheduled",
            "category": [
                "process"
            ],
            "reason": "\"Successfully assigned kube-system/kube-dns-1111111111-aaaaa to host.example.com\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-01T14:05:30Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "test-insert-id-001",
            "jsonPayload": {
                "apiVersion": "v1",
                "involvedObject": {
                    "fieldPath": "spec.containers{prometheus-to-sd}",
                    "kind": "Pod",
                    "name": "kube-dns-1111111111-aaaaa",
                    "resourceVersion": "6551",
                    "uid": "22222222-2222-2222-2222-222222222222"
                },
                "kind": "Event",
                "metadata": {
                    "creationTimestamp": "2022-06-01T14:05:30Z",
                    "managedFields": [
                        {
                            "apiVersion": "v1",
                            "fieldsType": "FieldsV1",
                            "fieldsV1": {
                                "f:count": {},
                                "f:firstTimestamp": {},
                                "f:involvedObject": {},
                                "f:lastTimestamp": {},
                                "f:message": {},
                                "f:reason": {},
                                "f:source": {
                                    "f:component": {},
                                    "f:host": {}
                                },
                                "f:type": {}
                            },
                            "manager": "kubelet",
                            "operation": "Update",
                            "time": "2022-06-01T14:05:30Z"
                        }
                    ],
                    "name": "kube-dns-1111111111-aaaaa.1111111111111111",
                    "resourceVersion": "954",
                    "uid": "33333333-3333-3333-3333-333333333333"
                },
                "reportingComponent": "default-scheduler",
                "source": {
                    "component": "default-scheduler"
                },
                "type": "Normal"
            },
            "logName": "User1",
            "receiveTimestamp": "2022-06-01T14:05:39.683992581Z",
            "severity": "INFO"
        },
        "orchestrator": {
            "api_version": "v1",
            "cluster": {
                "name": "cluster-1"
            },
            "namespace": "kube-system",
            "resource": {
                "name": "kube-dns-1111111111-aaaaa",
                "type": "k8s_pod"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-west1-c"
            }
        }
    }
    	
	```


=== "k8s_node.json"

    ```json
	
    {
        "message": "{\"insertId\":\"test-insert-id-004\",\"jsonPayload\":{\"apiVersion\":\"v1\",\"eventTime\":null,\"involvedObject\":{\"kind\":\"Node\",\"name\":\"host.example.com\",\"uid\":\"host.example.com\"},\"kind\":\"Event\",\"message\":\"{\\\"unmanaged\\\": {\\\"net.netfilter.nf_conntrack_buckets\\\": \\\"32768\\\"}}\",\"metadata\":{\"creationTimestamp\":\"2022-06-15T01:55:51Z\",\"managedFields\":[{\"apiVersion\":\"v1\",\"fieldsType\":\"FieldsV1\",\"fieldsV1\":{\"f:count\":{},\"f:firstTimestamp\":{},\"f:involvedObject\":{},\"f:lastTimestamp\":{},\"f:message\":{},\"f:reason\":{},\"f:source\":{\"f:component\":{},\"f:host\":{}},\"f:type\":{}},\"manager\":\"node-problem-detector\",\"operation\":\"Update\",\"time\":\"2022-06-15T01:55:51Z\"}],\"name\":\"gke-cluster-1-default-pool-11111111-aaaa.3333333333333333\",\"namespace\":\"default\",\"resourceVersion\":\"894\",\"uid\":\"55555555-5555-5555-5555-555555555555\"},\"reason\":\"NodeSysctlChange\",\"reportingComponent\":\"\",\"reportingInstance\":\"\",\"source\":{\"component\":\"sysctl-monitor\",\"host\":\"host.example.com\"},\"type\":\"Warning\"},\"logName\":\"User1\",\"receiveTimestamp\":\"2022-06-15T01:55:52.012275121Z\",\"resource\":{\"labels\":{\"cluster_name\":\"cluster-1\",\"location\":\"europe-central2-a\",\"node_name\":\"host.example.com\",\"project_id\":\"my-project\"},\"type\":\"k8s_node\"},\"severity\":\"WARNING\",\"timestamp\":\"2022-06-15T01:55:51Z\"}",
        "event": {
            "action": "NodeSysctlChange",
            "category": [
                "process"
            ],
            "reason": "\"{\\\"unmanaged\\\": {\\\"net.netfilter.nf_conntrack_buckets\\\": \\\"32768\\\"}}\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-15T01:55:51Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "test-insert-id-004",
            "jsonPayload": {
                "apiVersion": "v1",
                "involvedObject": {
                    "kind": "Node",
                    "name": "host.example.com",
                    "uid": "host.example.com"
                },
                "kind": "Event",
                "metadata": {
                    "creationTimestamp": "2022-06-15T01:55:51Z",
                    "managedFields": [
                        {
                            "apiVersion": "v1",
                            "fieldsType": "FieldsV1",
                            "fieldsV1": {
                                "f:count": {},
                                "f:firstTimestamp": {},
                                "f:involvedObject": {},
                                "f:lastTimestamp": {},
                                "f:message": {},
                                "f:reason": {},
                                "f:source": {
                                    "f:component": {},
                                    "f:host": {}
                                },
                                "f:type": {}
                            },
                            "manager": "node-problem-detector",
                            "operation": "Update",
                            "time": "2022-06-15T01:55:51Z"
                        }
                    ],
                    "name": "gke-cluster-1-default-pool-11111111-aaaa.3333333333333333",
                    "resourceVersion": "894",
                    "uid": "55555555-5555-5555-5555-555555555555"
                },
                "source": {
                    "component": "sysctl-monitor"
                },
                "type": "Warning"
            },
            "logName": "User1",
            "receiveTimestamp": "2022-06-15T01:55:52.012275121Z",
            "severity": "WARNING"
        },
        "host": {
            "name": "host.example.com"
        },
        "orchestrator": {
            "cluster": {
                "name": "cluster-1"
            },
            "namespace": "default",
            "resource": {
                "type": "k8s_node"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-central2-a"
            }
        }
    }
    	
	```


=== "k8s_textPayload.json"

    ```json
	
    {
        "message": "{\"insertId\":\"1wtrhknf2gg14w\",\"logName\":\"User1\",\"receiveTimestamp\":\"2022-06-16T09:42:59.259491841Z\",\"resource\":{\"labels\":{\"cluster_name\":\"cluster-1\",\"location\":\"europe-central2-a\",\"project_id\":\"my-project\"},\"type\":\"k8s_cluster\"},\"severity\":\"WARNING\",\"textPayload\":\"Event exporter started watching. Some events may have been lost up to this point.\",\"timestamp\":\"2022-06-16T09:42:39.200653463Z\"}",
        "event": {
            "category": [
                "process"
            ],
            "reason": "Event exporter started watching. Some events may have been lost up to this point.",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2022-06-16T09:42:39.200653Z",
        "cloud": {
            "project": {
                "id": "my-project"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "1wtrhknf2gg14w",
            "logName": "User1",
            "receiveTimestamp": "2022-06-16T09:42:59.259491841Z",
            "severity": "WARNING"
        },
        "orchestrator": {
            "cluster": {
                "name": "cluster-1"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-central2-a"
            }
        }
    }
    	
	```


=== "stdout_event_1.json"

    ```json
	
    {
        "message": "{\"insertId\":\"1111111111111111\",\"jsonPayload\":{\"additional\":{\"pixyl-analysis-id\":\"analysis-1111111-1\"},\"context\":\"default\",\"logger\":\"ai.gleamer.inference.core.wlm.ReaderThread.pixyl_loggers.loggers.GleamerJSONFormatter\",\"message\":\"{1: 1}\",\"thread\":\"W-8081-Thread-stdout\"},\"labels\":{\"compute.googleapis.com/resource_name\":\"gtest-resource\",\"k8s-pod/app_kubernetes_io/managed-by\":\"Manager\",\"k8s-pod/app_kubernetes_io/name\":\"test-integration-eu-3-3-0\",\"k8s-pod/app_kubernetes_io/version\":\"3.3.0\",\"k8s-pod/gleamer_ai/connector-name\":\"test-integration-eu\",\"k8s-pod/gleamer_ai/connector-version\":\"3.3.0\",\"k8s-pod/manager_sh/chart\":\"app-0.1.0\",\"k8s-pod/pod-template-hash\":\"1111111111\",\"logging.gke.io/top_level_controller_name\":\"test-integration-eu-3-3-0\",\"logging.gke.io/top_level_controller_type\":\"Deployment\"},\"logName\":\"User1\",\"receiveTimestamp\":\"2026-03-09T08:20:46.852786133Z\",\"resource\":{\"labels\":{\"cluster_name\":\"cluster-primary\",\"container_name\":\"app\",\"location\":\"europe-west1\",\"namespace_name\":\"connector\",\"pod_name\":\"test-integration-eu-3-3-0-1111111111-hq6kl\",\"project_id\":\"test\"},\"type\":\"k8s_container\"},\"severity\":\"INFO\",\"timestamp\":\"2026-03-09T08:20:43.016224684Z\"}",
        "event": {
            "category": [
                "process"
            ],
            "reason": "\"{1: 1}\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2026-03-09T08:20:43.016224Z",
        "cloud": {
            "project": {
                "id": "test"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "1111111111111111",
            "logName": "User1",
            "receiveTimestamp": "2026-03-09T08:20:46.852786133Z",
            "severity": "INFO"
        },
        "orchestrator": {
            "cluster": {
                "name": "cluster-primary"
            },
            "namespace": "connector",
            "resource": {
                "name": "test-integration-eu-3-3-0-1111111111-hq6kl",
                "type": "k8s_container"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-west1"
            }
        }
    }
    	
	```


=== "stdout_event_2.json"

    ```json
	
    {
        "message": "{\"insertId\":\"1111111111111111\",\"jsonPayload\":{\"hostName\":\"host-name\",\"loggerName\":\"logger.test.Integration\",\"mdc\":{\"messageId\":\"11111111111111111\",\"subscription\":\"projects/test/subscriptions/integration\"},\"message\":\"Received message 11111111111111111\",\"ndc\":\"\",\"sequence\":22068,\"threadId\":156,\"threadName\":\"Thread\",\"timestamp\":\"2026-03-09T08:48:59.658400674Z\"},\"labels\":{\"compute.googleapis.com/resource_name\":\"resource-name\",\"k8s-pod/app_kubernetes_io/managed-by\":\"Manager\",\"k8s-pod/app_kubernetes_io/name\":\"inference-consumer\",\"k8s-pod/app_kubernetes_io/version\":\"1.10.0\",\"k8s-pod/manager_sh/chart\":\"app-0.1.0\",\"k8s-pod/pod-template-hash\":\"789754fc8f\",\"logging.gke.io/top_level_controller_name\":\"inference-consumer\",\"logging.gke.io/top_level_controller_type\":\"Deployment\"},\"logName\":\"User1\",\"receiveTimestamp\":\"2026-03-09T08:49:02.892865366Z\",\"resource\":{\"labels\":{\"cluster_name\":\"cluster\",\"container_name\":\"app\",\"location\":\"europe-west1\",\"namespace_name\":\"inference\",\"pod_name\":\"host-name\",\"project_id\":\"test\"},\"type\":\"k8s_container\"},\"severity\":\"DEBUG\",\"timestamp\":\"2026-03-09T08:48:59.658510174Z\"}",
        "event": {
            "category": [
                "process"
            ],
            "reason": "\"Received message 11111111111111111\"",
            "type": [
                "change"
            ]
        },
        "@timestamp": "2026-03-09T08:48:59.658510Z",
        "cloud": {
            "project": {
                "id": "test"
            }
        },
        "google_kubernetes_engine": {
            "insertId": "1111111111111111",
            "logName": "User1",
            "receiveTimestamp": "2026-03-09T08:49:02.892865366Z",
            "severity": "DEBUG"
        },
        "orchestrator": {
            "cluster": {
                "name": "cluster"
            },
            "namespace": "inference",
            "resource": {
                "name": "host-name",
                "type": "k8s_container"
            },
            "type": "kubernetes"
        },
        "server": {
            "geo": {
                "name": "europe-west1"
            }
        }
    }
    	
	```





### Extracted Fields

The following table lists the fields that are extracted, normalized under the ECS format, analyzed and indexed by the parser. It should be noted that infered fields are not listed.

| Name | Type | Description                |
| ---- | ---- | ---------------------------|
|`@timestamp` | `date` | Date/time when the event originated. |
|`cloud.project.id` | `keyword` | The cloud project id. |
|`event.action` | `keyword` | The action captured by the event. |
|`event.category` | `keyword` | Event category. The second categorization field in the hierarchy. |
|`event.reason` | `keyword` | Reason why this event happened, according to the source |
|`event.type` | `keyword` | Event type. The third categorization field in the hierarchy. |
|`google_kubernetes_engine.insertId` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.MESSAGE` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.SYSLOG_IDENTIFIER` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._BOOT_ID` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._CAP_EFFECTIVE` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._COMM` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._GID` | `number` |  |
|`google_kubernetes_engine.jsonPayload._STREAM_ID` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._SYSTEMD_CGROUP` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._SYSTEMD_INVOCATION_ID` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._SYSTEMD_SLICE` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._SYSTEMD_UNIT` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._TRANSPORT` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload._UID` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.apiVersion` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.eventTime` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.involvedObject.fieldPath` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.involvedObject.kind` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.involvedObject.name` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.involvedObject.resourceVersion` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.involvedObject.uid` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.kind` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.metadata.creationTimestamp` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.metadata.managedFields` | `array` |  |
|`google_kubernetes_engine.jsonPayload.metadata.name` | `keyword` | Name of the Kubernetes object in the event metadata. |
|`google_kubernetes_engine.jsonPayload.metadata.resourceVersion` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.metadata.uid` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.reportingComponent` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.reportingInstance` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.source.component` | `keyword` |  |
|`google_kubernetes_engine.jsonPayload.type` | `keyword` |  |
|`google_kubernetes_engine.labels.authorization.k8s.io.decision` | `keyword` |  |
|`google_kubernetes_engine.logName` | `keyword` |  |
|`google_kubernetes_engine.receiveTimestamp` | `keyword` |  |
|`google_kubernetes_engine.severity` | `keyword` |  |
|`host.id` | `keyword` | Unique host id. |
|`host.name` | `keyword` | Name of the host. |
|`log.syslog.facility.code` | `long` | Syslog numeric facility of the event. |
|`log.syslog.priority` | `long` | Syslog priority of the event. |
|`orchestrator.api_version` | `keyword` | API version being used to carry out the action |
|`orchestrator.cluster.name` | `keyword` | Name of the cluster. |
|`orchestrator.namespace` | `keyword` | Namespace in which the action is taking place. |
|`orchestrator.resource.name` | `keyword` | Name of the resource being acted upon. |
|`orchestrator.resource.type` | `keyword` | Type of resource being acted upon. |
|`orchestrator.type` | `keyword` | Orchestrator cluster type (e.g. kubernetes, nomad or cloudfoundry). |
|`process.command_line` | `wildcard` | Full command line that started the process. |
|`process.executable` | `keyword` | Absolute path to the process executable. |
|`process.pid` | `long` | Process id. |
|`server.geo.name` | `keyword` | User-defined description of a location. |



For more information on the Intake Format, please find the code of the Parser, Smart Descriptions, and Supported Events [here](https://github.com/SEKOIA-IO/intake-formats/tree/main/Google Cloud/Google Kubernetes Engine).