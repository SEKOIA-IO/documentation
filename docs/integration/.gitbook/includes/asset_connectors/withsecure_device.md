---
title: WithSecure Elements Devices OCSF mapping
---

## OCSF Mapping for WithSecure Elements Devices

**OCSF Class:** `Device Inventory Info`

**Class UID:** `5001`

**OCSF Version:** `1.5.0`

## Information Collected

The WithSecure Elements Devices connector fetches comprehensive information and transforms it into the OCSF (Open Cybersecurity Schema Framework) format for standardized security monitoring and asset management.

### API Response Examples

#### WithSecure Elements computer sample
Sample device from WithSecure Elements API GET /devices/v1/devices

```json
{
  "id": "aaaaaaaa-0000-0000-0000-000000000001",
  "name": "SRV-WEB-01",
  "type": "computer",
  "state": "active",
  "company": {
    "id": "00000000-0000-0000-0000-000000000000",
    "name": "Example company"
  },
  "assetGroups": [
    {
      "id": "11111111-1111-1111-1111-111111111111",
      "name": "Servers"
    }
  ],
  "subscription": {
    "productVariant": "serverprotection_premium_rdr",
    "name": "EDR and EPP for Servers Premium",
    "key": "0000-0000-0000-0000-0000"
  },
  "os": {
    "name": "Windows Server 2022",
    "version": "21H2",
    "endOfLife": false
  },
  "lastUser": "SRV-WEB-01\\Administrator",
  "userPrincipalName": "",
  "dnsAddress": "SRV-WEB-01",
  "firewallState": "enabled",
  "protectionStatusOverview": "allOk",
  "macAddresses": "00-00-5E-00-53-01",
  "ipAddresses": "198.51.100.211/26",
  "publicIpAddress": "203.0.113.73",
  "computerModel": "Standard VM",
  "serialNumber": "00000000-0000-0000-0000-000000000001",
  "discEncryptionEnabled": false,
  "statusUpdateTimestamp": "2023-05-20T13:15:16.550Z",
  "registrationTimestamp": "2023-05-17T06:42:03.062Z",
  "lastRestartTime": "2023-05-19T08:00:00Z",
  "vmRiskScore": 42,
  "businessContext": "Public web server",
  "online": true
}
```

### Data Mapping Table

The following table shows how source data is mapped to OCSF model fields:

| Source Field | OCSF Field Path | Description | Data Type | Logic |
|--------------|-----------------|-------------|-----------|-------|
| `static: 2` | `activity_id` | OCSF activity ID – always 2 for Collect | `integer` | - |
| `static: Collect` | `activity_name` | OCSF activity name | `string` | - |
| `static: Discovery` | `category_name` | OCSF category name | `string` | - |
| `static: 5` | `category_uid` | OCSF category UID | `integer` | - |
| `static: Device Inventory Info` | `class_name` | OCSF class name | `string` | - |
| `static: 5001` | `class_uid` | OCSF class UID | `integer` | - |
| `static: Device Inventory Info: Collect` | `type_name` | OCSF type name | `string` | - |
| `static: 500102` | `type_uid` | OCSF type UID | `integer` | - |
| `static: Informational` | `severity` | Event severity | `string` | - |
| `static: 1` | `severity_id` | Event severity ID | `integer` | - |
| `statusUpdateTimestamp` | `time` | Event time | `timestamp` | ISO 8601 to Unix epoch; current time when absent |
| `static: WithSecure Elements` | `metadata.product.name` | Product name | `string` | - |
| `static: WithSecure` | `metadata.product.vendor_name` | Product vendor | `string` | - |
| `static: 1.5.0` | `metadata.version` | OCSF schema version | `string` | - |
| `id` | `device.uid` | Unique device identifier | `string` | Direct mapping |
| `name, dnsAddress, id` | `device.hostname` | Device hostname | `string` | First non-empty value |
| `name` | `device.name` | Device name | `string` | Direct mapping |
| `businessContext` | `device.desc` | Context of the device set by the administrator | `string` | Direct mapping, not set when empty |
| `serialNumber` | `device.uid_alt` | Alternate device identifier | `string` | Direct mapping |
| `type, subscription.productVariant, os.name` | `device.type_id` | Device type ID | `integer` | mobile → 5 (Mobile); connector → 1 (Server); computer → 1 (Server) when productVariant is a server subscription (serversecurity, serverprotection_premium, serverprotection_premium_rdr, rdr_server) or os.name contains 'Server', otherwise 2 (Desktop); anything else → 0 (Unknown) |
| `type, subscription.productVariant, os.name` | `device.type` | Device type | `string` | Caption of device.type_id |
| `computerModel` | `device.model` | Device model | `string` | Direct mapping |
| `os.name, os.version` | `device.os.name` | Operating system name | `string` | OS name followed by its version when present |
| `os.name` | `device.os.type_id` | Operating system type ID | `integer` | Keyword match on the lowercased name: windows → 100, ipados → 302, ios → 301, android → 201, mac → 300, linux distributions → 200, otherwise 0 |
| `os.name` | `device.os.type` | Operating system type | `string` | Caption of device.os.type_id |
| `ipAddresses, ipv6Addresses` | `device.ip` | Primary IP address | `string` | First IPv4 address of the comma-separated list without its prefix length; first IPv6 address otherwise |
| `ipAddresses` | `device.subnet` | Device subnet | `string` | Network of the first IPv4 address given in CIDR notation |
| `ipAddresses, ipv6Addresses, macAddresses` | `device.network_interfaces` | Network interfaces | `array` | A single interface holding both addresses when the device has exactly one IP and one MAC address; otherwise one interface per IP address (IPv4 then IPv6) and one per MAC address. MAC addresses normalized to AA:BB:CC:DD:EE:FF, link-local IP addresses dropped. The first interface carries the device name as hostname |
| `registrationTimestamp` | `device.created_time` | Registration time of the device | `timestamp` | ISO 8601 to Unix epoch |
| `registrationTimestamp` | `device.first_seen_time` | First time the device was seen | `timestamp` | ISO 8601 to Unix epoch |
| `statusUpdateTimestamp` | `device.last_seen_time` | Last status update of the device | `timestamp` | ISO 8601 to Unix epoch |
| `lastRestartTime` | `device.boot_time` | Last boot time | `timestamp` | ISO 8601 to Unix epoch, not set when the date is invalid |
| `company.id` | `device.org.uid` | Organization identifier | `string` | Direct mapping |
| `company.name` | `device.org.name` | Organization name | `string` | Direct mapping |
| `assetGroups` | `device.groups` | Device groups | `array` | One group (uid from id, name from name) per asset group with a name |
| `static: true` | `device.is_managed` | Devices listed by WithSecure Elements are managed | `boolean` | - |
| `protectionStatusOverview` | `device.is_compliant` | Device compliance | `boolean` | allOk → true; warning, critical → false; otherwise not set |
| `vmRiskScore` | `device.risk_score` | Vulnerability management risk score | `integer` | Rounded to an integer |
| `static: compliance` | `enrichments.name` | Enrichment name | `string` | - |
| `static: hygiene` | `enrichments.value` | Enrichment value | `string` | - |
| `firewallState` | `enrichments.data.Firewall_status` | Firewall status | `string` | enabled → Enabled; disabled, disabledByGpo → Disabled; other states not set |
| `encryptedDrives, discEncryptionEnabled` | `enrichments.data.Storage_encryption` | Storage encryption | `object` | One partition per encrypted drive named by drive, Enabled or Disabled from protectionStatus (drives without protectionStatus skipped); otherwise a single 'system' partition from discEncryptionEnabled |
| `lastUser, userPrincipalName, email` | `enrichments.data.Users` | Users of the device | `array` | Distinct non-empty values |
| `dnsAddress` | `enrichments.data.Full_qualified_domain_name` | Fully qualified domain name | `string` | Set only when the DNS name contains a dot |

### OCSF Model Structure

#### Device Inventory Info – WithSecure Elements
Transformed WithSecure device to OCSF Device Inventory Info

```json
{
  "activity_id": 2,
  "activity_name": "Collect",
  "category_name": "Discovery",
  "category_uid": 5,
  "class_name": "Device Inventory Info",
  "class_uid": 5001,
  "type_name": "Device Inventory Info: Collect",
  "type_uid": 500102,
  "severity": "Informational",
  "severity_id": 1,
  "time": 1684588516.55,
  "metadata": {
    "product": {
      "name": "WithSecure Elements",
      "vendor_name": "WithSecure"
    },
    "version": "1.5.0"
  },
  "device": {
    "type_id": 1,
    "type": "Server",
    "uid": "aaaaaaaa-0000-0000-0000-000000000001",
    "os": {
      "name": "Windows Server 2022 21H2",
      "type": "windows",
      "type_id": 100
    },
    "hostname": "SRV-WEB-01",
    "boot_time": 1684483200.0,
    "created_time": 1684305723.062,
    "desc": "Public web server",
    "first_seen_time": 1684305723.062,
    "groups": [
      {
        "name": "Servers",
        "uid": "11111111-1111-1111-1111-111111111111"
      }
    ],
    "ip": "198.51.100.211",
    "is_compliant": true,
    "is_managed": true,
    "last_seen_time": 1684588516.55,
    "model": "Standard VM",
    "name": "SRV-WEB-01",
    "network_interfaces": [
      {
        "hostname": "SRV-WEB-01",
        "ip": "198.51.100.211",
        "mac": "00:00:5E:00:53:01"
      }
    ],
    "org": {
      "name": "Example company",
      "uid": "00000000-0000-0000-0000-000000000000"
    },
    "risk_score": 42,
    "subnet": "198.51.100.192/26",
    "uid_alt": "00000000-0000-0000-0000-000000000001"
  },
  "enrichments": [
    {
      "name": "compliance",
      "value": "hygiene",
      "data": {
        "Firewall_status": "Enabled",
        "Storage_encryption": {
          "partitions": {
            "system": "Disabled"
          }
        },
        "Users": [
          "SRV-WEB-01\\Administrator"
        ]
      }
    }
  ]
}
```
