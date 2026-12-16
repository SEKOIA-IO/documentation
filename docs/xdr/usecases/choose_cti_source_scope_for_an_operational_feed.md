# Choose the right CTI source scope for your security workflow

Sekoia Intelligence combines proprietary research with curated external intelligence for detection, threat hunting, and investigation. Use the complete feed by default, and create a source-filtered feed when storage, processing, licensing, or downstream-tool constraints require a narrower scope.

## When a long source list creates the wrong question

Your SOC is preparing to connect Sekoia CTI to a firewall, DNS filter, EDR, SIEM, or threat intelligence platform. While creating a feed, you open the **Sources** filter and see many entries, including Sekoia projects, websites, monitoring capabilities, and external sources.

The number of entries doesn't mean that you need to select only a few of them. Some sources correspond to a single report or a limited research activity and don't continuously generate a large stream of new indicators. Filtering them out by default can reduce your coverage without reducing a meaningful amount of data.

Your team therefore needs to choose between two approaches:

- Use the complete feed when coverage is the priority and data volume is acceptable.
- Create a source-filtered feed when a security tool, storage limit, processing capacity, or license requires a narrower scope.

## Do it in Sekoia

Create a feed that matches the operational purpose of the security tool that consumes it. You decide whether filtering is necessary, select individual sources when required, choose the output format, and validate the resulting feed before you connect it to production.

## Before you start

- Permission to manage CTI feeds in your community
- The tool that will consume the feed, and the indicator types it supports: domains, IP addresses, URLs, hashes, or structured CTI objects
- The storage, processing, licensing, or request-size constraints of that tool
- An allowlist of trusted infrastructure, if the feed will be used for firewall or DNS blocking

## Decide whether to filter sources

Use the complete feed when data volume isn't a constraint, when you need maximum coverage, or when the feed supports broad detection, threat hunting, or investigation.

Create a filtered feed when the consuming tool can't process the complete dataset, when storage or processing costs must be controlled, or when licensing limits the volume or type of indicators that you can consume.

Don't filter sources only because the source list is long. Base the filter on the operational requirements of the use case, not on an assumption that some sources are less reliable than others.

## Select sources according to the operational purpose

Select individual sources according to the indicator types and detections that the consuming tool can use.

| Source | Main purpose | Main IoC types | Typical use |
| --- | --- | --- | --- |
| **Sekoia C2 Tracker** | Tracks command-and-control infrastructure using characteristics such as certificates, HTTP headers, and web server responses. | Domains, IP addresses, and URLs | Firewall, DNS, network detection, and infrastructure tracking |
| **Sekoia YARA Tracker** | Uses YARA rules for malware research, collection, and identification. | File hashes | EDR detection, malware identification, and endpoint investigations |
| **Sekoia Malware Watcher** | Continuously collects malware IoCs and malware configurations. | Hashes, plus some domains and IP addresses | EDR detection, malware monitoring, and threat hunting |
| **Sekoia** | Contains Sekoia-collected intelligence that isn't assigned to another dedicated source. | URLs and domains | Web filtering, DNS monitoring, and general network detection |
| **Sekoia Honeypot** | Collects intelligence from honeypots that observe common Internet activity and attacks against exposed services. | URLs and hashes, plus some domains and IP addresses | Network detection, exploitation monitoring, and threat hunting |
| **Sekoia Active C2 Monitoring** | Proactively tracks and interrogates command-and-control infrastructure, including through C2 emulation, botnet interrogation, and the collection of commands or malware updates. | Hashes and URLs | Active C2 monitoring, malware tracking, and proactive detection |
| **Sekoia Watering-Hole Monitoring** | Monitors curated legitimate websites for suspicious content injections and changes associated with watering-hole activity. | Domains and URLs | Web protection, threat hunting, and watering-hole detection |
| **Sekoia HTTPSkan** | Clusters and analyzes HTTP-based infrastructure. | Domains | Infrastructure analysis, domain monitoring, and threat hunting |

The **Sources** filter has no single option that groups all Sekoia proprietary sources. Select each source value that matches the operational requirements of the feed.

To check which objects and indicator types a source provides before you add it to the feed, go to **Observe > Intelligence**, select **Filters**, then filter on **Sources**.

## Create the feed

1. In the navigation menu, select **Observe > Feeds**.
2. Click **+ New Feed**.
3. Enter a name that describes the operational purpose of the feed, such as `Firewall network indicators` or `EDR malware hashes`.
4. To include only the objects the consuming tool can use, select the **Object type** filters. For an indicator feed, select **Indicator**.
5. When a reduced scope is required, select the individual values in the **Sources** filter.
6. Select the allowed **TLP levels**.
7. When the consuming tool is used for active detection or blocking, select the option to exclude expired or revoked indicators.
8. Click **Next**.
9. Select the output **Format** that matches the consuming tool:
    - **Text** for firewall or DNS blocklists that require one value per line
    - **JSON / STIX** for CTI platforms and integrations that require structured intelligence
    - **CSV** for analysis or controlled exports
    - **Custom** when the consuming tool requires a specific output template
10. Click **Save**.

The feed is now available for internal filtering and for external dissemination through its API and TAXII links.

!!! note "Objects per call"
    Text exports support up to 10,000 objects per call. JSON / STIX, CSV, and custom exports of a regular feed support up to 2,000 objects per call.

## Apply the feed to network blocking

When the feed is used for a firewall or DNS filter, focus it on network indicators that the tool can block, such as domains and IP addresses.

Refresh the feed often enough for the security control to receive current indicators. Maintain an allowlist of trusted infrastructure to reduce the risk of blocking legitimate services.

## Apply the feed to hash detection

When the feed is used for endpoint or malware detection, hash-based sources provide file indicators. Plan for more operational maintenance than for network blocklists: hash blocking depends on endpoint coverage and file-type support, and expired or revoked indicators need appropriate handling.

## Validate the feed

1. In the navigation menu, select **Observe > Intelligence**.
2. Select **Filters**.
3. Select **Feeds**.
4. Select the feed that you created.
5. To check what each source contributes to the feed, add a **Sources** filter.
6. To confirm the scope, review the sources, indicator types, TLP levels, and validity status of the returned objects.
7. In the navigation menu, select **Observe > Feeds**.
8. To retrieve the consumption links, select **Disseminate** in the **Actions (⋯)** menu of the feed.

Validate the feed with a non-production consumer before you connect it to a production blocking or detection control.

## Result

Your CTI feed now has a scope that matches the requirements of the consuming tool. When coverage is the priority, the complete feed keeps intelligence from Sekoia projects and curated external sources. When operational constraints require a narrower scope, a feed filtered on individual sources reduces the data sent downstream without treating any source as unreliable.

## Related articles

- [Feeds](/cti/features/consume/feeds.md): Overview of how feeds scope CTI and distribute it to external tools.
- [Create a feed](/cti/features/consume/create_feed.md): How to configure feed filters, formats, sorting, and dissemination settings.
- [Manage feeds](/cti/features/consume/manage_feeds.md): How to manage existing feeds and retrieve their dissemination links.
- [Intelligence](/cti/features/consume/intelligence.md): How to search the Intelligence database and filter results by source, IoC type, and feed.
- [Implement a blocklist in Sekoia](/xdr/usecases/playbook/implement_blocklist.md): How to publish observable values to a firewall or proxy through an IOC Collection feed.
- [Intelligence Center API](/cti/features/integrations/api.md): Reference for consuming filtered intelligence programmatically.
- [TAXII](/cti/features/integrations/taxii.md): How to consume Sekoia CTI through TAXII 2.1.
- [Step 2: Investigate and disseminate threat intelligence](/getting_started/intelligence_step2_read_threat_reports.md): How to investigate reports and disseminate intelligence to security tools.
