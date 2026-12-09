
### Raw Events Samples { data-search-exclude }

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


=== "gke_container_runtime2"


    ```json
	{
        "insertId": "mf28fmdkt05bbyjk",
        "jsonPayload": {
            "_CAP_EFFECTIVE": "1ffffffffff",
            "_BOOT_ID": "e61a95dc40fd44f6ba5c6bfcb18b46a2",
            "_SYSTEMD_CGROUP": "/system.slice/containerd.service",
            "_PID": "1478",
            "_SYSTEMD_INVOCATION_ID": "ebd8a874b9bf4797a358a0403ec7e1e7",
            "_EXE": "/usr/bin/containerd",
            "_TRANSPORT": "stdout",
            "_SYSTEMD_SLICE": "system.slice",
            "MESSAGE": "time=\"2022-06-01T14:01:35.371006269Z\" level=info msg=\"StopContainer for \\\"4c2b21624d4488ea8305bec91bb58135e840ab50b779da3db19ddf87864a760e\\\" with timeout 30 (s)\"",
            "_CMDLINE": "/usr/bin/containerd",
            "_STREAM_ID": "949cd6779ed34897a1b74883881ddfe8",
            "_HOSTNAME": "host.example.com",
            "_COMM": "containerd",
            "SYSLOG_IDENTIFIER": "containerd",
            "_MACHINE_ID": "3fa273bf9f602a2286f55eac7ffa6d36",
            "_GID": "0",
            "_SYSTEMD_UNIT": "containerd.service",
            "PRIORITY": "6",
            "SYSLOG_FACILITY": "3",
            "_UID": "0"
        },
        "resource": {
            "type": "k8s_node",
            "labels": {
                "cluster_name": "cluster-1",
                "project_id": "my-project",
                "node_name": "host.example.com",
                "location": "europe-west1-c"
            }
        },
        "timestamp": "2022-06-01T14:01:35.371492Z",
        "logName": "User1",
        "receiveTimestamp": "2022-06-01T14:01:36.219094561Z"
    }
    ```



=== "gke_log_id_event"


    ```json
	{
        "insertId": "test-insert-id-001",
        "jsonPayload": {
            "reportingComponent": "",
            "reason": "Pulling",
            "eventTime": null,
            "reportingInstance": "",
            "kind": "Event",
            "message": "Pulling image \"gke.gcr.io/prometheus-to-sd:v0.11.3-gke.0\"",
            "apiVersion": "v1",
            "type": "Normal",
            "source": {
                "host": "host.example.com",
                "component": "kubelet"
            },
            "metadata": {
                "resourceVersion": "954",
                "creationTimestamp": "2022-06-01T14:05:30Z",
                "namespace": "kube-system",
                "managedFields": [
                    {
                        "manager": "kubelet",
                        "apiVersion": "v1",
                        "fieldsV1": {
                            "f:message": {},
                            "f:involvedObject": {},
                            "f:lastTimestamp": {},
                            "f:source": {
                                "f:host": {},
                                "f:component": {}
                            },
                            "f:type": {},
                            "f:reason": {},
                            "f:count": {},
                            "f:firstTimestamp": {}
                        },
                        "operation": "Update",
                        "fieldsType": "FieldsV1",
                        "time": "2022-06-01T14:05:30Z"
                    }
                ],
                "uid": "33333333-3333-3333-3333-333333333333",
                "name": "kube-dns-1111111111-aaaaa.1111111111111111"
            },
            "involvedObject": {
                "resourceVersion": "6551",
                "namespace": "kube-system",
                "fieldPath": "spec.containers{prometheus-to-sd}",
                "apiVersion": "v1",
                "name": "kube-dns-1111111111-aaaaa",
                "uid": "22222222-2222-2222-2222-222222222222",
                "kind": "Pod"
            }
        },
        "resource": {
            "type": "k8s_pod",
            "labels": {
                "location": "europe-west1-c",
                "namespace_name": "kube-system",
                "cluster_name": "cluster-1",
                "pod_name": "kube-dns-1111111111-aaaaa",
                "project_id": "my-project"
            }
        },
        "timestamp": "2022-06-01T14:05:30Z",
        "severity": "INFO",
        "logName": "User1",
        "receiveTimestamp": "2022-06-01T14:05:39.683992581Z"
    }
    ```



=== "gke_log_id_event2"


    ```json
	{
        "insertId": "test-insert-id-002",
        "jsonPayload": {
            "eventTime": null,
            "reportingInstance": "",
            "type": "Warning",
            "reportingComponent": "",
            "metadata": {
                "resourceVersion": "960",
                "name": "host.example.com",
                "namespace": "kube-system",
                "uid": "66666666-6666-6666-6666-666666666666",
                "creationTimestamp": "2022-06-01T14:05:33Z",
                "managedFields": [
                    {
                        "apiVersion": "v1",
                        "operation": "Update",
                        "fieldsV1": {
                            "f:firstTimestamp": {},
                            "f:involvedObject": {},
                            "f:reason": {},
                            "f:count": {},
                            "f:lastTimestamp": {},
                            "f:type": {},
                            "f:message": {},
                            "f:source": {
                                "f:component": {}
                            }
                        },
                        "manager": "kube-controller-manager",
                        "time": "2022-06-01T14:05:33Z",
                        "fieldsType": "FieldsV1"
                    }
                ]
            },
            "apiVersion": "v1",
            "kind": "Event",
            "message": "Failed to update endpoint kube-system/kube-dns: Operation cannot be fulfilled on endpoints \"kube-dns\": the object has been modified; please apply your changes to the latest version and try again",
            "source": {
                "component": "endpoint-controller"
            },
            "involvedObject": {
                "apiVersion": "v1",
                "uid": "44444444-4444-4444-4444-444444444444",
                "kind": "Endpoints",
                "namespace": "kube-system",
                "resourceVersion": "7416",
                "name": "kube-dns"
            },
            "reason": "FailedToUpdateEndpoint"
        },
        "resource": {
            "type": "k8s_cluster",
            "labels": {
                "cluster_name": "cluster-1",
                "location": "europe-west1-c",
                "project_id": "my-project"
            }
        },
        "timestamp": "2022-06-01T14:05:33Z",
        "severity": "WARNING",
        "logName": "User1",
        "receiveTimestamp": "2022-06-01T14:05:39.683992581Z"
    }
    ```



=== "gke_log_id_event3"


    ```json
	{
        "insertId": "test-insert-id-003",
        "jsonPayload": {
            "involvedObject": {
                "namespace": "kube-system",
                "uid": "22222222-2222-2222-2222-222222222222",
                "kind": "Pod",
                "resourceVersion": "6551",
                "fieldPath": "spec.containers{prometheus-to-sd}",
                "apiVersion": "v1",
                "name": "kube-dns-1111111111-aaaaa"
            },
            "kind": "Event",
            "apiVersion": "v1",
            "eventTime": null,
            "reportingInstance": "",
            "metadata": {
                "managedFields": [
                    {
                        "time": "2022-06-01T14:05:32Z",
                        "manager": "kubelet",
                        "fieldsType": "FieldsV1",
                        "operation": "Update",
                        "apiVersion": "v1",
                        "fieldsV1": {
                            "f:count": {},
                            "f:type": {},
                            "f:involvedObject": {},
                            "f:source": {
                                "f:component": {},
                                "f:host": {}
                            },
                            "f:reason": {},
                            "f:firstTimestamp": {},
                            "f:message": {},
                            "f:lastTimestamp": {}
                        }
                    }
                ],
                "namespace": "kube-system",
                "creationTimestamp": "2022-06-01T14:05:32Z",
                "name": "kube-dns-1111111111-aaaaa.2222222222222222",
                "resourceVersion": "959",
                "uid": "11111111-1111-1111-1111-111111111111"
            },
            "message": "Created container prometheus-to-sd",
            "reason": "Created",
            "type": "Normal",
            "source": {
                "host": "host.example.com",
                "component": "kubelet"
            },
            "reportingComponent": ""
        },
        "resource": {
            "type": "k8s_pod",
            "labels": {
                "project_id": "my-project",
                "namespace_name": "kube-system",
                "cluster_name": "cluster-1",
                "pod_name": "kube-dns-1111111111-aaaaa",
                "location": "europe-west1-c"
            }
        },
        "timestamp": "2022-06-01T14:05:32Z",
        "severity": "INFO",
        "logName": "User1",
        "receiveTimestamp": "2022-06-01T14:05:39.683992581Z"
    }
    ```



=== "gke_log_id_event_scheduled"


    ```json
	{
        "insertId": "test-insert-id-001",
        "jsonPayload": {
            "reportingComponent": "default-scheduler",
            "reason": "Scheduled",
            "eventTime": null,
            "reportingInstance": "",
            "kind": "Event",
            "message": "Successfully assigned kube-system/kube-dns-1111111111-aaaaa to host.example.com",
            "apiVersion": "v1",
            "type": "Normal",
            "source": {
                "component": "default-scheduler"
            },
            "metadata": {
                "resourceVersion": "954",
                "creationTimestamp": "2022-06-01T14:05:30Z",
                "namespace": "kube-system",
                "managedFields": [
                    {
                        "manager": "kubelet",
                        "apiVersion": "v1",
                        "fieldsV1": {
                            "f:message": {},
                            "f:involvedObject": {},
                            "f:lastTimestamp": {},
                            "f:source": {
                                "f:host": {},
                                "f:component": {}
                            },
                            "f:type": {},
                            "f:reason": {},
                            "f:count": {},
                            "f:firstTimestamp": {}
                        },
                        "operation": "Update",
                        "fieldsType": "FieldsV1",
                        "time": "2022-06-01T14:05:30Z"
                    }
                ],
                "uid": "33333333-3333-3333-3333-333333333333",
                "name": "kube-dns-1111111111-aaaaa.1111111111111111"
            },
            "involvedObject": {
                "resourceVersion": "6551",
                "namespace": "kube-system",
                "fieldPath": "spec.containers{prometheus-to-sd}",
                "apiVersion": "v1",
                "name": "kube-dns-1111111111-aaaaa",
                "uid": "22222222-2222-2222-2222-222222222222",
                "kind": "Pod"
            }
        },
        "resource": {
            "type": "k8s_pod",
            "labels": {
                "location": "europe-west1-c",
                "namespace_name": "kube-system",
                "cluster_name": "cluster-1",
                "pod_name": "kube-dns-1111111111-aaaaa",
                "project_id": "my-project"
            }
        },
        "timestamp": "2022-06-01T14:05:30Z",
        "severity": "INFO",
        "logName": "User1",
        "receiveTimestamp": "2022-06-01T14:05:39.683992581Z"
    }
    ```



=== "k8s_node"


    ```json
	{
        "insertId": "test-insert-id-004",
        "jsonPayload": {
            "apiVersion": "v1",
            "eventTime": null,
            "involvedObject": {
                "kind": "Node",
                "name": "host.example.com",
                "uid": "host.example.com"
            },
            "kind": "Event",
            "message": "{\"unmanaged\": {\"net.netfilter.nf_conntrack_buckets\": \"32768\"}}",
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
                "namespace": "default",
                "resourceVersion": "894",
                "uid": "55555555-5555-5555-5555-555555555555"
            },
            "reason": "NodeSysctlChange",
            "reportingComponent": "",
            "reportingInstance": "",
            "source": {
                "component": "sysctl-monitor",
                "host": "host.example.com"
            },
            "type": "Warning"
        },
        "logName": "User1",
        "receiveTimestamp": "2022-06-15T01:55:52.012275121Z",
        "resource": {
            "labels": {
                "cluster_name": "cluster-1",
                "location": "europe-central2-a",
                "node_name": "host.example.com",
                "project_id": "my-project"
            },
            "type": "k8s_node"
        },
        "severity": "WARNING",
        "timestamp": "2022-06-15T01:55:51Z"
    }
    ```



=== "k8s_textPayload"


    ```json
	{
        "insertId": "1wtrhknf2gg14w",
        "logName": "User1",
        "receiveTimestamp": "2022-06-16T09:42:59.259491841Z",
        "resource": {
            "labels": {
                "cluster_name": "cluster-1",
                "location": "europe-central2-a",
                "project_id": "my-project"
            },
            "type": "k8s_cluster"
        },
        "severity": "WARNING",
        "textPayload": "Event exporter started watching. Some events may have been lost up to this point.",
        "timestamp": "2022-06-16T09:42:39.200653463Z"
    }
    ```



=== "stdout_event_1"


    ```json
	{
        "insertId": "1111111111111111",
        "jsonPayload": {
            "additional": {
                "pixyl-analysis-id": "analysis-1111111-1"
            },
            "context": "default",
            "logger": "ai.gleamer.inference.core.wlm.ReaderThread.pixyl_loggers.loggers.GleamerJSONFormatter",
            "message": "{1: 1}",
            "thread": "W-8081-Thread-stdout"
        },
        "labels": {
            "compute.googleapis.com/resource_name": "gtest-resource",
            "k8s-pod/app_kubernetes_io/managed-by": "Manager",
            "k8s-pod/app_kubernetes_io/name": "test-integration-eu-3-3-0",
            "k8s-pod/app_kubernetes_io/version": "3.3.0",
            "k8s-pod/gleamer_ai/connector-name": "test-integration-eu",
            "k8s-pod/gleamer_ai/connector-version": "3.3.0",
            "k8s-pod/manager_sh/chart": "app-0.1.0",
            "k8s-pod/pod-template-hash": "1111111111",
            "logging.gke.io/top_level_controller_name": "test-integration-eu-3-3-0",
            "logging.gke.io/top_level_controller_type": "Deployment"
        },
        "logName": "User1",
        "receiveTimestamp": "2026-03-09T08:20:46.852786133Z",
        "resource": {
            "labels": {
                "cluster_name": "cluster-primary",
                "container_name": "app",
                "location": "europe-west1",
                "namespace_name": "connector",
                "pod_name": "test-integration-eu-3-3-0-1111111111-hq6kl",
                "project_id": "test"
            },
            "type": "k8s_container"
        },
        "severity": "INFO",
        "timestamp": "2026-03-09T08:20:43.016224684Z"
    }
    ```



=== "stdout_event_2"


    ```json
	{
        "insertId": "1111111111111111",
        "jsonPayload": {
            "hostName": "host-name",
            "loggerName": "logger.test.Integration",
            "mdc": {
                "messageId": "11111111111111111",
                "subscription": "projects/test/subscriptions/integration"
            },
            "message": "Received message 11111111111111111",
            "ndc": "",
            "sequence": 22068,
            "threadId": 156,
            "threadName": "Thread",
            "timestamp": "2026-03-09T08:48:59.658400674Z"
        },
        "labels": {
            "compute.googleapis.com/resource_name": "resource-name",
            "k8s-pod/app_kubernetes_io/managed-by": "Manager",
            "k8s-pod/app_kubernetes_io/name": "inference-consumer",
            "k8s-pod/app_kubernetes_io/version": "1.10.0",
            "k8s-pod/manager_sh/chart": "app-0.1.0",
            "k8s-pod/pod-template-hash": "789754fc8f",
            "logging.gke.io/top_level_controller_name": "inference-consumer",
            "logging.gke.io/top_level_controller_type": "Deployment"
        },
        "logName": "User1",
        "receiveTimestamp": "2026-03-09T08:49:02.892865366Z",
        "resource": {
            "labels": {
                "cluster_name": "cluster",
                "container_name": "app",
                "location": "europe-west1",
                "namespace_name": "inference",
                "pod_name": "host-name",
                "project_id": "test"
            },
            "type": "k8s_container"
        },
        "severity": "DEBUG",
        "timestamp": "2026-03-09T08:48:59.658510174Z"
    }
    ```



