---
title: EasyVista Devices OCSF mapping
---

## OCSF Mapping for EasyVista Devices

**OCSF Class:** `Device Inventory Info`

**Class UID:** `5001`

**OCSF Version:** `1.5.0`

## Information Collected

The EasyVista Devices connector fetches comprehensive information and transforms it into the OCSF (Open Cybersecurity Schema Framework) format for standardized security monitoring and asset management.

### API Response Examples

#### EasyVista Asset Sample
Single asset record from GET /api/v1/{account}/assets, with the fields requested by the connector.

```json
{
  "HREF": "https://company.easyvista.com/api/v1/50004/assets/9479",
  "ASSET_ID": "9479",
  "ASSET_LABEL": "Web server",
  "ASSET_TAG": "00000000-0000-4000-8000-000000009479",
  "SERIAL_NUMBER": "SN-0000-9479",
  "NETWORK_IDENTIFIER": "SRV-WEB01.corp.example.com",
  "SERVER_TYPE_ID": "2",
  "DEPARTMENT_ID": "5",
  "DEPARTMENT_PATH": "IT/Infrastructure",
  "ENTRY_DATE": "2018-06-01",
  "INSTALLATION_DATE": "2018-07-03",
  "LAST_UPDATE": "2026-10-01T06:17:46.297-05:00",
  "LAST_AUTOMATIC_DISCOVERY": "2026-10-30T08:00:00.000+01:00",
  "REMOVED_DATE": "",
  "RECYCLED_DATE": "",
  "LOCATION": {"CITY": "Paris", "LOCATION_PATH": "Europe/France/Paris", "LOCATION_ID": "66"},
  "EMPLOYEE": {"E_MAIL": "jane.doe@example.com", "LAST_NAME": "Doe"},
  "CATALOG_ASSET": {"ARTICLE_MODEL": "PowerEdge 860", "SMBIOS_NAME": "PowerEdge 860", "CATALOG_ID": "3544"}
}
```

### Data Mapping Table

The following table shows how source data is mapped to OCSF model fields:

| Source Field | OCSF Field Path | Description | Data Type | Logic |
|--------------|-----------------|-------------|-----------|-------|
| `static: 2` | `activity_id` | OCSF activity ID | `integer` | Always 2 for 'Collect' activity |
| `static: 5001` | `class_uid` | OCSF class ID | `integer` | Device Inventory Info class |
| `static: 500102` | `type_uid` | OCSF type ID | `integer` | Device Inventory Info: Collect |
| `LAST_UPDATE` | `time` | Event time | `timestamp` | ISO 8601 date converted to epoch seconds; collection time when empty |
| `ASSET_ID` | `device.uid` | Unique identifier of the device | `string` | Direct mapping |
| `NETWORK_IDENTIFIER` | `device.hostname` | Device hostname | `string` | Lowercased first label of the name (sekoia_automation_models split_hostname). Assets without a usable network identifier (licenses, contracts, placeholders such as unknown) are not collected |
| `NETWORK_IDENTIFIER` | `device.domain` | Domain of the device | `string` | Remaining labels when the network identifier is a valid fully qualified name |
| `NETWORK_IDENTIFIER` | `device.name` | Device name | `string` | Direct mapping |
| `ASSET_LABEL` | `device.desc` | Description of the device | `string` | Direct mapping |
| `SERIAL_NUMBER, ASSET_TAG` | `device.uid_alt` | Alternate identifier of the device | `string` | Serial number, else asset tag |
| `SERVER_TYPE_ID` | `device.type_id` | Device type ID | `integer` | 1 (Server) when a server type is set, else 0 (Unknown) |
| `SERVER_TYPE_ID` | `device.type` | Device type | `string` | Server when a server type is set, else Unknown |
| `CATALOG_ASSET.ARTICLE_MODEL, CATALOG_ASSET.SMBIOS_NAME` | `device.model` | Device model | `string` | Catalog article model, else SMBIOS name |
| `LOCATION.CITY` | `device.location.city` | City of the device | `string` | Direct mapping |
| `DEPARTMENT_ID` | `device.groups.uid` | Identifier of the department group | `string` | One group for the department of the asset, when DEPARTMENT_PATH is set |
| `DEPARTMENT_PATH` | `device.groups.name` | Name of the department group | `string` | Direct mapping |
| `INSTALLATION_DATE, ENTRY_DATE` | `device.created_time, device.first_seen_time` | Creation time of the device | `timestamp` | Installation date, else entry date, converted to epoch seconds |
| `LAST_AUTOMATIC_DISCOVERY` | `device.last_seen_time` | Last time the device was seen | `timestamp` | Converted to epoch seconds |
| `EMPLOYEE.E_MAIL` | `enrichments.data.Users` | Users of the device | `list` | Email of the employee owning the asset |
| `NETWORK_IDENTIFIER` | `enrichments.data.Full_qualified_domain_name` | Fully qualified domain name of the device | `string` | Lowercased fully qualified name (sekoia_automation_models build_fqdn), only when it is a valid DNS name |
| `static: compliance` | `enrichments.name` | Enrichment name | `string` | Name of the enrichment holding the users and the FQDN |
| `static: hygiene` | `enrichments.value` | Enrichment value | `string` | Value of the enrichment holding the users and the FQDN |
| `static: EasyVista Service Manager` | `metadata.product.name` | Product that reported the device | `string` | Product name |
| `static: EasyVista` | `metadata.product.vendor_name` | Vendor of the product | `string` | Product vendor |

### OCSF Model Structure

#### EasyVista Device
OCSF output of the asset sample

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
  "time": 1790853466.297,
  "metadata": {
    "product": {"name": "EasyVista Service Manager", "vendor_name": "EasyVista"},
    "version": "1.5.0"
  },
  "device": {
    "type_id": 1,
    "type": "Server",
    "uid": "9479",
    "location": {"city": "Paris"},
    "hostname": "srv-web01",
    "domain": "corp.example.com",
    "name": "SRV-WEB01.corp.example.com",
    "desc": "Web server",
    "uid_alt": "SN-0000-9479",
    "model": "PowerEdge 860",
    "groups": [{"name": "IT/Infrastructure", "uid": "5"}],
    "created_time": 1530576000.0,
    "first_seen_time": 1530576000.0,
    "last_seen_time": 1793343600.0
  },
  "enrichments": [
    {
      "name": "compliance",
      "value": "hygiene",
      "data": {
        "Users": ["jane.doe@example.com"],
        "Full_qualified_domain_name": "srv-web01.corp.example.com"
      }
    }
  ]
}
```
