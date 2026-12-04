# FAQ

## IP

### Is the IP behind `intake.sekoia.io` static?

 intake.sekoia.io is the fully qualified domain name you use to ship logs into the Sekoia.io platform—whether over Syslog or HTTP. While the service’s IP addresses are generally stable, they may change at any time without notice.

To avoid interruptions, we strongly recommend:

- Allowlisting the FQDN intake.sekoia.io in your firewall or proxy rather than individual IPs.
- Relying on DNS resolution (with a short TTL) so that any upstream changes propagate automatically.

If your security policy absolutely requires IP-based rules:

Maintain your own DNS lookups for intake.sekoia.io.
1. Monitor the domain’s A-records for updates.
2. Update your firewall allowlists promptly when the IPs change.

### Is the IP behind `api.sekoia.io` static?

 api.sekoia.io is the fully qualified domain name used by Sekoia.io agents for:

- Initial enrollment and authentication
- Automatic software updates
- Policy downloads and status reporting

Although the underlying IP addresses are generally stable, they may change without notice. To ensure uninterrupted agent management, we strongly recommend:

- Allowlisting the FQDN api.sekoia.io in your firewall or proxy rather than individual IPs
- Relying on DNS resolution with a short TTL so that any changes propagate automatically

If your security policy absolutely requires IP-based rules:

1. Perform your own DNS lookups for api.sekoia.io at regular intervals.
2. Monitor the domain’s A-records for any additions or removals.
3. Promptly update your firewall or proxy rules whenever you detect a change.

### Outgoing IP addresses for playbooks runs and connectors


For all the actions available in the Playbooks section of Sekoia.io (including connectors used to retrieve logs from external sources), we use a number of outbound IP addresses. The full list is publicly accessible and can be retrieved at the following URL: [https://api.sekoia.io/outgoing-ips](https://api.sekoia.io/outgoing-ips) for FRA1, or https://api.'region'.sekoia.io/outgoing-ips for other regions. This can be used to setup filtering, including automating it using the link.

We try to make this list as stable as possible, but events out of our control may result in modifications. If any changes occur, we are committed to providing our customers with advance notice of at least two weeks, either via a dedicated communication, or via our [status page](https://status.sekoia.io/).


### How to debug Rsyslog’s forward configuration to Sekoia.io?

If you use Rsyslog to forward your logs to Sekoia.io, you will probably have a section like this in your configuration files:

```
template(name="SEKOIAIOUnboundTemplate" type="string" string="<%pri%>1 %timestamp:::date-rfc3339% %hostname% %app-name% %procid% LOG [SEKOIA@53288 intake_key=\"jOK5bMVXz5Iz7gfogQDbCcC7l7S2IrOs5\"] %msg%\n")
if $programname startswith 'unbound' then @@(o)intake.sekoia.io:10514;SEKOIAIOUnboundTemplate

```

If you want to retrieve the raw data that is forwarded to Sekoia.io, you can duplicate the last line and make Rsyslog dump logs to a local file:

```
if $programname startswith 'unbound' then /tmp/nginx-output.log;SEKOIAIOUnboundTemplate
```

This way, you will be able to exactly identify what data is sent to Sekoia.io.


```
# tail -n 1 /tmp/nginx-output.log
<30>1 2021-01-13T14:52:06.934860+01:00 ote unbound - LOG [SEKOIA@53288 intake_key="jOK5bMVXz5Iz7gfogQDbCcC7l7S2IrOs5"]  [596451:0] info: 127.0.0.1 intake.sekoia.io. A IN
```


## Logs

### Can I access logs older than my hot storage period?
Yes. If your subscription includes cold storage (**Archiving**, you can request the temporary restoration of archived events. 

To understand how tiers work, see our article on [Data storage and retention](data_storage_retention.md). 

To start a restoration, follow the procedure to [restore data from cold storage](restore_data_cold_storage.md).

**Restoration flow**

<img style="max-width:100%" alt="Archiving diagram" src="/xdr/FAQ/archiving_process.png">


## Best Practices for Development and Interaction with Our Product to Avoid Being Blocked by Our WAF

Web Application Firewalls (WAF) are crucial components for the security of web applications. They protect against various threats by filtering and monitoring HTTP traffic between a web application and the Internet. Our AI-based WAF uses a credibility score to determine the reliability of users and their interactions with our product. This article explores why we use a WAF, the specifics of our AI WAF, the main types of anomalies clients may encounter, and provides recommendations and best practices for interacting with our product without getting blocked.

### 1. Why Use a WAF?

A WAF is an indispensable security tool for protecting web applications against common attacks such as SQL injections, cross-site scripting (XSS), DDoS attacks, and other web-based threats. By using a WAF, we can:

- Prevent attacks by filtering malicious requests before they reach the application.
- Monitor traffic in real-time to detect and quickly respond to suspicious behavior.
- Protect sensitive data by preventing unauthorized access.
- Ensure application availability by minimizing interruptions due to attacks.

### 2. Specifics of an AI-Based WAF

Our AI-based WAF goes beyond traditional security rules by using machine learning algorithms to evaluate user credibility. The credibility score is calculated based on various behaviors and interactions. Here are some specifics:

- **Credibility Score Calculation**: The AI analyzes user behavior over periods of about ten seconds. Repeated anomalies lower the user's credibility.
- **Reputation Update Cycles**: The user's reputation is updated in cycles, averaging every 30 seconds. If suspicious behaviors persist, the user will be blocked.
- **Types of Anomalies**: The WAF detects security anomalies (scans, SSRF, injections, exploits, protocol manipulations), and behaviors exceeding fixed and dynamic (AI based) thresholds.

### 3. Main Types of Anomalies Clients May Encounter

Anomalies are evaluated in real-time and can impact the user's credibility. Here are the main types of anomalies:

- **Security Anomalies**:

    - Security scans, SSRF, injections, exploitation of vulnerabilities, protocol manipulations.

- **Anomalies Relative to Fixed Thresholds**:

    - **Response Time**: Requests taking more than 10 seconds of CPU/memory processing.
    - **Request Frequency**: More than 100 requests per second.
    - **Authentication**: Strengthened mechanisms on authentication management pages.

- **Anomalies Relative to Smart Thresholds**:

    - **Response Time**: Limit requests to less than 100 ms per second over a 10-second period.
    - **Error Requests**: Do not exceed 8 errors/s (4XX or 5XX codes) per 5-second period.

{% hint style="info" %}
**Error Code 429**: Indicates rate limiting when too many requests are received in a short time.

A 429 on the push of an asset connector does not come from the WAF: it comes from the rate limits of asset connectors, or from the storage limits of custom asset connectors. See [Diagnose push errors](https://docs.sekoia.com/sekoia-solutions/reveal/reveal_asset_connectors_troubleshoot#diagnose-push-errors).
{% endhint %}

### 4. Recommendations and Best Practices

To avoid being blocked by our WAF, it is important to follow these best practices when interacting with our API and the product UI in general:

- **Optimize Requests**: Avoid requests that consume too many resources (no more than 100 ms per request).
- **Limit Request Frequency**: Do not exceed 5 requests per second.
- **Handle Errors**: Pause scripts if the return code is 4XX or 5XX for 2 requests within a 10-second period.
- **Impact Duration**: In case of blocking, the user will be impacted for between 30 seconds and 10 minutes (randomized duration).

{% hint style="info" %}
Users sharing the same VPN exit point will be considered as a single user. Ensure that multiple users accessing the service through the same VPN do not collectively exceed the recommended limits.
{% endhint %}

By following these recommendations, you can improve the user experience and ensure smooth interaction with our product while respecting the security measures implemented by our WAF.
