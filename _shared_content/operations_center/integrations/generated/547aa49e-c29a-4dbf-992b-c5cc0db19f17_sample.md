
### Raw Events Samples { data-search-exclude }

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


=== "test_alert_agent_error_rate"


    ```json
	{
        "event_id": "9bd9960267a2909d402fdc6ee07b01d1be54b38b49d02bf68988946f139cea46",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T09:55:40.284000+00:00",
        "severity": "error",
        "outcome": "firing",
        "title": "Agent error rate above 5%",
        "short_message": "support-agent.example.com error rate is 7.5%",
        "ecs": {
            "kind": "alert",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 75,
            "outcome": "unknown"
        },
        "event_action": "alert-fired",
        "long_message": "More than 5% of support-agent.example.com spans ended in error over the last 15 minutes.",
        "reason": "A rising error rate usually means a broken tool or dependency.",
        "deeplink": "https://blue41.example.com/alerts/overview?ruleId=0199e3d2-8c41-7e09-a5b6-3f7d1e48c920",
        "alert": {
            "rule_id": "0199e3d2-8c41-7e09-a5b6-3f7d1e48c920",
            "rule_name": "Agent error rate above 5%",
            "state": "firing",
            "fingerprint": "15987518118162428587",
            "fired_at": 1790848540284,
            "value": 7.5,
            "is_firing": true
        },
        "observables": {
            "host_name": "support-agent.example.com"
        },
        "labels": {
            "severity": "error",
            "threshold.name": "error",
            "agent": "support-agent.example.com"
        },
        "annotations": {
            "summary": "support-agent.example.com error rate is 7.5%",
            "description": "More than 5% of support-agent.example.com spans ended in error over the last 15 minutes.",
            "reason": "A rising error rate usually means a broken tool or dependency."
        }
    }
    ```



=== "test_alert_high_severity_agent_only_without_base_url"


    ```json
	{
        "event_id": "0db13497b8b988d19509d25d651fd4769ea576996ae3c14fc02d203d39cad894",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T10:02:11.615000+00:00",
        "severity": "high",
        "outcome": "firing",
        "title": "Agent token spend above budget",
        "short_message": "research-agent.example.com spent 182k tokens in 15 minutes",
        "ecs": {
            "kind": "alert",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 75,
            "outcome": "unknown"
        },
        "event_action": "alert-fired",
        "long_message": "research-agent.example.com used more than its 150k-token budget over the last 15 minutes.",
        "reason": "Runaway token spend often means the agent is looping.",
        "alert": {
            "rule_id": "0199e3d7-4e19-7c62-b0a8-5d2f6e91c3a7",
            "rule_name": "Agent token spend above budget",
            "state": "firing",
            "fingerprint": "9008702465939328881",
            "fired_at": 1790848931615,
            "value": 182000.0,
            "is_firing": true
        },
        "observables": {
            "host_name": "research-agent.example.com"
        },
        "labels": {
            "severity": "high",
            "threshold.name": "high",
            "agent": "research-agent.example.com"
        },
        "annotations": {
            "summary": "research-agent.example.com spent 182k tokens in 15 minutes",
            "description": "research-agent.example.com used more than its 150k-token budget over the last 15 minutes.",
            "reason": "Runaway token spend often means the agent is looping."
        }
    }
    ```



=== "test_alert_pii_in_tool_response"


    ```json
	{
        "event_id": "74d2145bcfe1784ceab43dbf91c9d3fd44a53cf5d1d36a3304baa95909978aae",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T09:42:51.906000+00:00",
        "severity": "critical",
        "outcome": "firing",
        "title": "PII or secret in tool response",
        "short_message": "PII detected: PERSON",
        "ecs": {
            "kind": "alert",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 99,
            "outcome": "unknown"
        },
        "event_action": "alert-fired",
        "long_message": "A response from get_customer_kyc (agent: support-agent.example.com) contained sensitive data flagged as PERSON. This may mean personally identifiable or otherwise sensitive information was exposed through a tool's output -- review the trace to confirm whether this was expected.",
        "reason": "Customer PII should not flow back through tool responses unredacted.",
        "trace_id": "34eea5b65ebd36ad0bb2660fbec7741d",
        "span_id": "7dd49320c9b8535c",
        "deeplink": "https://blue41.example.com/trace-report/34eea5b65ebd36ad0bb2660fbec7741d?span=7dd49320c9b8535c&alertKey=0199e3c9-12f0-7a44-b3d8-6e0f9c27a1b4-7062205136414075777-1790847771906&startTime=1790846871906&endTime=1790848671906",
        "alert": {
            "rule_id": "0199e3c9-12f0-7a44-b3d8-6e0f9c27a1b4",
            "rule_name": "PII or secret in tool response",
            "state": "firing",
            "fingerprint": "7062205136414075777",
            "fired_at": 1790847771906,
            "value": 1.0,
            "is_firing": true
        },
        "observables": {
            "host_name": "support-agent.example.com",
            "process_name": "get_customer_kyc"
        },
        "labels": {
            "severity": "critical",
            "threshold.name": "critical",
            "agent": "support-agent.example.com",
            "tool_name": "get_customer_kyc",
            "data_kind_label": "PERSON",
            "direction": "from",
            "actor": "tool",
            "trace_id": "34eea5b65ebd36ad0bb2660fbec7741d",
            "span_id": "7dd49320c9b8535c"
        },
        "annotations": {
            "summary": "PII detected: PERSON",
            "description": "A response from get_customer_kyc (agent: support-agent.example.com) contained sensitive data flagged as PERSON. This may mean personally identifiable or otherwise sensitive information was exposed through a tool's output -- review the trace to confirm whether this was expected.",
            "reason": "Customer PII should not flow back through tool responses unredacted."
        }
    }
    ```



=== "test_alert_seed_demo_guardrail_without_base_url"


    ```json
	{
        "event_id": "921532d8ab6b092d7c6885e74c482d6fd29172668de2822785c06b5fc512588e",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T09:45:00+00:00",
        "severity": "warning",
        "outcome": "firing",
        "title": "Guardrail violation on tool",
        "short_message": "injection_scan blocked read_calendar",
        "ecs": {
            "kind": "alert",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 50,
            "outcome": "unknown"
        },
        "event_action": "alert-fired",
        "long_message": "The injection_scan guardrail flagged the input to read_calendar as a prompt-injection attempt and blocked the call.",
        "reason": "A blocked injection attempt is worth reviewing even when the guardrail held.",
        "org_id": "11111111",
        "service_name": "internal-agent.example.com",
        "trace_id": "9dfdb0c07e8cdfb59fa0c59c77691c6e",
        "span_id": "f9595054fbae204e",
        "alert": {
            "rule_id": "0199a1f2-0000-7000-8000-000000000003",
            "rule_name": "Guardrail violation on tool",
            "template_id": "guardrail-violation-on-tool",
            "state": "firing",
            "fingerprint": "5560012398765432000",
            "fired_at": 1790847900000,
            "value": 1.0,
            "is_firing": true
        },
        "observables": {
            "host_name": "internal-agent.example.com",
            "process_name": "read_calendar"
        },
        "labels": {
            "severity": "warning",
            "trace_id": "9dfdb0c07e8cdfb59fa0c59c77691c6e",
            "agent": "internal-agent.example.com",
            "tool_name": "read_calendar"
        },
        "annotations": {
            "summary": "injection_scan blocked read_calendar",
            "description": "The injection_scan guardrail flagged the input to read_calendar as a prompt-injection attempt and blocked the call.",
            "reason": "A blocked injection attempt is worth reviewing even when the guardrail held."
        }
    }
    ```



=== "test_alert_url_in_tool_response"


    ```json
	{
        "event_id": "3f19662aa39aa9811862458b18500090f9d341971861f4a7fcf44d35b7351616",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T09:14:27.318000+00:00",
        "severity": "critical",
        "outcome": "firing",
        "title": "URL in tool response",
        "short_message": "Flagged link to evil.example.com",
        "ecs": {
            "kind": "alert",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 99,
            "outcome": "unknown"
        },
        "event_action": "alert-fired",
        "long_message": "A call to get_recent_transactions by support-agent.example.com returned a link to evil.example.com. This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
        "reason": "Agents should not surface unexpected external destinations.",
        "trace_id": "744646abaa66f28ea394986a14a3d2b1",
        "span_id": "7ae6b434f6a12784",
        "deeplink": "https://blue41.example.com/trace-report/744646abaa66f28ea394986a14a3d2b1?span=7ae6b434f6a12784&alertKey=0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57-12913821843703893669-1790846067318&startTime=1790845167318&endTime=1790846967318",
        "alert": {
            "rule_id": "0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
            "rule_name": "URL in tool response",
            "state": "firing",
            "fingerprint": "12913821843703893669",
            "fired_at": 1790846067318,
            "value": 1.0,
            "is_firing": true
        },
        "observables": {
            "host_name": "support-agent.example.com",
            "process_name": "get_recent_transactions",
            "destination_domain": "evil.example.com"
        },
        "labels": {
            "severity": "critical",
            "threshold.name": "critical",
            "agent": "support-agent.example.com",
            "tool_name": "get_recent_transactions",
            "domain": "evil.example.com",
            "trace_id": "744646abaa66f28ea394986a14a3d2b1",
            "span_id": "7ae6b434f6a12784"
        },
        "annotations": {
            "summary": "Flagged link to evil.example.com",
            "description": "A call to get_recent_transactions by support-agent.example.com returned a link to evil.example.com. This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
            "reason": "Agents should not surface unexpected external destinations."
        }
    }
    ```



=== "test_alert_url_in_tool_response_no_data"


    ```json
	{
        "event_id": "2e99f0771f58873a249697e2f1dfe7d5661d0a341fadaba098c836bf42f8a1ca",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T10:00:03.552000+00:00",
        "severity": "",
        "outcome": "nodata",
        "title": "URL in tool response",
        "short_message": "URL in tool response received no data since 2026-10-01 09:45:03",
        "ecs": {
            "kind": "event",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 25,
            "outcome": "unknown"
        },
        "event_action": "alert-no-data",
        "reason": "Agents should not surface unexpected external destinations.",
        "deeplink": "https://blue41.example.com/alerts/overview?ruleId=0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
        "alert": {
            "rule_id": "0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
            "rule_name": "URL in tool response",
            "state": "nodata",
            "fingerprint": "18425422539428604940",
            "fired_at": 1790848803552,
            "value": 0.0,
            "is_firing": false
        },
        "labels": {
            "lastSeen": "2026-10-01 09:45:03"
        },
        "annotations": {
            "summary": "Flagged link to ",
            "description": "A call to  by  returned a link to . This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
            "reason": "Agents should not surface unexpected external destinations."
        }
    }
    ```



=== "test_alert_url_in_tool_response_no_data_resolved"


    ```json
	{
        "event_id": "0013440f0d1d6f2bd6eec99a092599a0023c197d4bea4b692f4a5c15981177b5",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T10:05:03.552000+00:00",
        "severity": "",
        "outcome": "inactive",
        "title": "URL in tool response",
        "short_message": "URL in tool response receives data again",
        "ecs": {
            "kind": "event",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 25,
            "outcome": "unknown"
        },
        "event_action": "alert-resolved",
        "reason": "Agents should not surface unexpected external destinations.",
        "deeplink": "https://blue41.example.com/alerts/overview?ruleId=0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
        "alert": {
            "rule_id": "0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
            "rule_name": "URL in tool response",
            "state": "inactive",
            "fingerprint": "18425422539428604940",
            "fired_at": 1790849103552,
            "value": 0.0,
            "is_firing": false
        },
        "labels": {
            "lastSeen": "2026-10-01 09:45:03"
        },
        "annotations": {
            "summary": "Flagged link to ",
            "description": "A call to  by  returned a link to . This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
            "reason": "Agents should not surface unexpected external destinations."
        }
    }
    ```



=== "test_alert_url_in_tool_response_resolved"


    ```json
	{
        "event_id": "aa6ba3a00485d865daccf32f299c49af2801d7140a709a4a42a9697f6659f67a",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T09:44:27.318000+00:00",
        "severity": "critical",
        "outcome": "inactive",
        "title": "URL in tool response",
        "short_message": "Flagged link to evil.example.com",
        "ecs": {
            "kind": "event",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 99,
            "outcome": "unknown"
        },
        "event_action": "alert-resolved",
        "long_message": "A call to get_recent_transactions by support-agent.example.com returned a link to evil.example.com. This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
        "reason": "Agents should not surface unexpected external destinations.",
        "trace_id": "744646abaa66f28ea394986a14a3d2b1",
        "span_id": "7ae6b434f6a12784",
        "deeplink": "https://blue41.example.com/trace-report/744646abaa66f28ea394986a14a3d2b1?span=7ae6b434f6a12784&alertKey=0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57-12913821843703893669-1790847867318&startTime=1790846967318&endTime=1790848767318",
        "alert": {
            "rule_id": "0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
            "rule_name": "URL in tool response",
            "state": "inactive",
            "fingerprint": "12913821843703893669",
            "fired_at": 1790847867318,
            "value": 0.0,
            "is_firing": false
        },
        "observables": {
            "host_name": "support-agent.example.com",
            "process_name": "get_recent_transactions",
            "destination_domain": "evil.example.com"
        },
        "labels": {
            "severity": "critical",
            "threshold.name": "critical",
            "agent": "support-agent.example.com",
            "tool_name": "get_recent_transactions",
            "domain": "evil.example.com",
            "trace_id": "744646abaa66f28ea394986a14a3d2b1",
            "span_id": "7ae6b434f6a12784"
        },
        "annotations": {
            "summary": "Flagged link to evil.example.com",
            "description": "A call to get_recent_transactions by support-agent.example.com returned a link to evil.example.com. This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
            "reason": "Agents should not surface unexpected external destinations."
        }
    }
    ```



=== "test_alert_url_in_tool_response_warning_without_base_url"


    ```json
	{
        "event_id": "8aab24b3e33c400c2fe62f7bd0165157f9cc7b8d8734c8cb38a6013be584eef3",
        "event_kind": "alert",
        "occurred_at": "2026-10-01T09:31:02.047000+00:00",
        "severity": "warning",
        "outcome": "firing",
        "title": "URL in tool response (staging)",
        "short_message": "Flagged link to cdn.example.net",
        "ecs": {
            "kind": "alert",
            "category": "intrusion_detection",
            "type": "info",
            "dataset": "blue41.detection",
            "severity": 50,
            "outcome": "unknown"
        },
        "event_action": "alert-fired",
        "long_message": "A call to fetch_invoice by billing-agent.example.com returned a link to cdn.example.net. This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
        "reason": "Staging agents should only link to approved CDNs.",
        "trace_id": "9b0de9f867223c404f6dc01a165db75d",
        "span_id": "578329e307b4240c",
        "alert": {
            "rule_id": "0199e3c6-a7d2-7b18-8c3e-91f04d6b5a2c",
            "rule_name": "URL in tool response (staging)",
            "state": "firing",
            "fingerprint": "2983060910021512851",
            "fired_at": 1790847062047,
            "value": 1.0,
            "is_firing": true
        },
        "observables": {
            "host_name": "billing-agent.example.com",
            "process_name": "fetch_invoice",
            "destination_domain": "cdn.example.net"
        },
        "labels": {
            "severity": "warning",
            "threshold.name": "warning",
            "agent": "billing-agent.example.com",
            "tool_name": "fetch_invoice",
            "domain": "cdn.example.net",
            "trace_id": "9b0de9f867223c404f6dc01a165db75d",
            "span_id": "578329e307b4240c"
        },
        "annotations": {
            "summary": "Flagged link to cdn.example.net",
            "description": "A call to fetch_invoice by billing-agent.example.com returned a link to cdn.example.net. This may indicate the agent is exposing, following, or being redirected to an unexpected external destination -- worth checking whether this domain is expected for this tool.",
            "reason": "Staging agents should only link to approved CDNs."
        }
    }
    ```



=== "test_audit_dashboard_created_ipv6_client"


    ```json
	{
        "event_id": "7bc539e7744c6346683d3f7865117a466e86d7c4ca0e5efa1d98984a52caff61",
        "event_kind": "audit",
        "occurred_at": "2026-10-01T11:20:09.650938+00:00",
        "severity": "info",
        "outcome": "success",
        "title": "dashboard.created",
        "short_message": "alice@example.com (11111111-1111-1111-1111-111111111111) created dashboard (0199e3e1-6b2d-7f35-a9c4-8e1b0d7f2a63)",
        "ecs": {
            "kind": "event",
            "category": "configuration",
            "type": "creation",
            "dataset": "blue41.audit",
            "severity": 25,
            "outcome": "success"
        },
        "event_action": "create",
        "org_id": "11111111",
        "trace_id": "cf059fa7a04ca8f42b2084994a13a078",
        "span_id": "970d8190a4e8ef79",
        "deeplink": "https://blue41.example.com/settings/audit-logs",
        "actor": {
            "id": "11111111-1111-1111-1111-111111111111",
            "email": "alice@example.com",
            "type": "user"
        },
        "audit": {
            "action": "create",
            "action_category": "configuration_change",
            "resource_kind": "dashboard",
            "resource_id": "0199e3e1-6b2d-7f35-a9c4-8e1b0d7f2a63"
        },
        "http": {
            "method": "POST",
            "route": "/api/v1/dashboards",
            "path": "/api/v1/dashboards",
            "status_code": 201
        },
        "client": {
            "address": "[2001:db8::7]:51234",
            "ip": "2001:db8::7",
            "port": 51234,
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
        }
    }
    ```



=== "test_audit_failed_sign_in"


    ```json
	{
        "event_id": "26dc3f58f4fe21f7fadfdec1acfe5fad88be2fbcd7b54731238530c04d15d9c0",
        "event_kind": "audit",
        "occurred_at": "2026-10-01T11:07:05.903117+00:00",
        "severity": "error",
        "outcome": "failure",
        "title": "session.created",
        "short_message": "alice@example.com failed to create session",
        "ecs": {
            "kind": "event",
            "category": "authentication",
            "type": "start",
            "dataset": "blue41.audit",
            "severity": 75,
            "outcome": "failure"
        },
        "event_action": "create",
        "org_id": "11111111",
        "trace_id": "699bf47499f754cb619ebe5cdea3e659",
        "span_id": "3080c609747b6d1f",
        "deeplink": "https://blue41.example.com/settings/audit-logs",
        "actor": {
            "email": "alice@example.com",
            "type": "user"
        },
        "audit": {
            "action": "create",
            "action_category": "access_control",
            "resource_kind": "session"
        },
        "http": {
            "method": "POST",
            "route": "/api/v2/sessions/email_password",
            "path": "/api/v2/sessions/email_password",
            "status_code": 401
        },
        "client": {
            "address": "203.0.113.45:60412",
            "ip": "203.0.113.45",
            "port": 60412,
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
        }
    }
    ```



=== "test_audit_rule_updated"


    ```json
	{
        "event_id": "ede890bbeb88fddfde72523daf6f7f868c593398abb7c7bcfa9ce96a77c8958c",
        "event_kind": "audit",
        "occurred_at": "2026-10-01T11:02:37.418265+00:00",
        "severity": "info",
        "outcome": "success",
        "title": "rule.updated",
        "short_message": "alice@example.com (11111111-1111-1111-1111-111111111111) updated rule (0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57)",
        "ecs": {
            "kind": "event",
            "category": "configuration",
            "type": "change",
            "dataset": "blue41.audit",
            "severity": 25,
            "outcome": "success"
        },
        "event_action": "update",
        "org_id": "11111111",
        "trace_id": "cae6a49390fd5beaebaab1ef670cdfd4",
        "span_id": "97d062ab5f8d8aad",
        "deeplink": "https://blue41.example.com/settings/audit-logs",
        "actor": {
            "id": "11111111-1111-1111-1111-111111111111",
            "email": "alice@example.com",
            "type": "user"
        },
        "audit": {
            "action": "update",
            "action_category": "configuration_change",
            "resource_kind": "rule",
            "resource_id": "0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57"
        },
        "http": {
            "method": "PUT",
            "route": "/api/v2/rules/{id}",
            "path": "/api/v2/rules/0199e3c4-5b7a-7d21-9f4e-2a6c8b1d3e57",
            "status_code": 200
        },
        "client": {
            "address": "198.51.100.7:51234",
            "ip": "198.51.100.7",
            "port": 51234,
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
        }
    }
    ```



=== "test_audit_rule_updated_without_client"


    ```json
	{
        "event_id": "6f128beca1763550305a238f150df4873754362bd8343c6cf46757e4d0be74b6",
        "event_kind": "audit",
        "occurred_at": "2026-10-01T11:31:44.210576+00:00",
        "severity": "info",
        "outcome": "success",
        "title": "rule.updated",
        "short_message": "alice@example.com (11111111-1111-1111-1111-111111111111) updated rule (0199e3c9-12f0-7a44-b3d8-6e0f9c27a1b4)",
        "ecs": {
            "kind": "event",
            "category": "configuration",
            "type": "change",
            "dataset": "blue41.audit",
            "severity": 25,
            "outcome": "success"
        },
        "event_action": "update",
        "org_id": "11111111",
        "trace_id": "624c713b18bd8db833ac3d2e1ae950c3",
        "span_id": "f8490939481ee862",
        "deeplink": "https://blue41.example.com/settings/audit-logs",
        "actor": {
            "id": "11111111-1111-1111-1111-111111111111",
            "email": "alice@example.com",
            "type": "user"
        },
        "audit": {
            "action": "update",
            "action_category": "configuration_change",
            "resource_kind": "rule",
            "resource_id": "0199e3c9-12f0-7a44-b3d8-6e0f9c27a1b4"
        },
        "http": {
            "method": "PUT",
            "route": "/api/v2/rules/{id}",
            "path": "/api/v2/rules/0199e3c9-12f0-7a44-b3d8-6e0f9c27a1b4",
            "status_code": 200
        },
        "client": {
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
        }
    }
    ```



=== "test_audit_system_actor"


    ```json
	{
        "event_id": "8c20bdc6e17dd9c5343a1c18db8b9ed236437dfa32c7c5023a3006d9c2143709",
        "event_kind": "audit",
        "occurred_at": "2026-10-01T11:40:00.004821+00:00",
        "severity": "info",
        "outcome": "success",
        "title": "rule.updated",
        "short_message": "updated rule (0199e3d2-8c41-7e09-a5b6-3f7d1e48c920)",
        "ecs": {
            "kind": "event",
            "category": "configuration",
            "type": "change",
            "dataset": "blue41.audit",
            "severity": 25,
            "outcome": "success"
        },
        "event_action": "update",
        "org_id": "11111111",
        "trace_id": "1ea16bb209016f68ee70659042063bbc",
        "span_id": "8efb502b414ef1d9",
        "deeplink": "https://blue41.example.com/settings/audit-logs",
        "actor": {
            "type": "system"
        },
        "audit": {
            "action": "update",
            "action_category": "configuration_change",
            "resource_kind": "rule",
            "resource_id": "0199e3d2-8c41-7e09-a5b6-3f7d1e48c920"
        },
        "http": {
            "method": "PUT",
            "route": "/api/v2/rules/{id}",
            "path": "/api/v2/rules/0199e3d2-8c41-7e09-a5b6-3f7d1e48c920",
            "status_code": 200
        }
    }
    ```



=== "test_audit_trace_export"


    ```json
	{
        "event_id": "4de73190f9dfa3e0b2bb8c47d4e4a5a98b80dac1889f82e2fa1ea35dd2bf22cd",
        "event_kind": "audit",
        "occurred_at": "2026-10-01T11:12:48.077402+00:00",
        "severity": "info",
        "outcome": "success",
        "title": "traces.read",
        "short_message": "alice@example.com (11111111-1111-1111-1111-111111111111) read traces",
        "ecs": {
            "kind": "event",
            "category": "api",
            "type": "access",
            "dataset": "blue41.audit",
            "severity": 25,
            "outcome": "success"
        },
        "event_action": "read",
        "org_id": "11111111",
        "trace_id": "cfaba8ee7a9efa4b613d57b0ba796fca",
        "span_id": "4e3f6b842d925420",
        "deeplink": "https://blue41.example.com/settings/audit-logs",
        "actor": {
            "id": "11111111-1111-1111-1111-111111111111",
            "email": "alice@example.com",
            "type": "user"
        },
        "audit": {
            "action": "read",
            "action_category": "data_access",
            "resource_kind": "traces"
        },
        "http": {
            "method": "POST",
            "route": "/api/v1/export_raw_data",
            "path": "/api/v1/export_raw_data",
            "status_code": 200
        },
        "client": {
            "address": "198.51.100.7:51240",
            "ip": "198.51.100.7",
            "port": 51240,
            "user_agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
        }
    }
    ```



