---
title: Google Workspace Devices OCSF mapping
---

## OCSF Mapping for Google Workspace Devices

**OCSF Class:** `Device Inventory Info`

**Class UID:** `5001`

**OCSF Version:** `1.6.0`

## Information Collected

The Google Workspace Devices connector fetches comprehensive information and transforms it into the OCSF (Open Cybersecurity Schema Framework) format for standardized security monitoring and asset management.

### API Response Examples

#### Company laptop
Device returned by the Cloud Identity devices.list endpoint

```json
{
  "name": "devices/a1b2c3d4-0000-4000-8000-000000000001",
  "deviceId": "7c1f0000-0000-4000-8000-000000000001",
  "createTime": "2025-01-10T08:00:00Z",
  "lastSyncTime": "2026-12-01T09:30:00Z",
  "ownerType": "COMPANY",
  "model": "ThinkPad X1",
  "osVersion": "Windows 10.0.22631",
  "deviceType": "WINDOWS",
  "serialNumber": "PF3ABCDE",
  "wifiMacAddresses": [
    "00:00:5e:00:53:01"
  ],
  "manufacturer": "Lenovo",
  "managementState": "APPROVED",
  "encryptionState": "ENCRYPTED",
  "hostname": "LAPTOP-JANE.corp.example.com"
}
```

#### Device user
Device user returned by the Cloud Identity devices.deviceUsers.list endpoint

```json
{
  "name": "devices/a1b2c3d4-0000-4000-8000-000000000001/deviceUsers/u-1",
  "userEmail": "jane.doe@example.com",
  "managementState": "APPROVED",
  "lastSyncTime": "2026-12-01T09:30:00Z"
}
```

### Data Mapping Table

The following table shows how source data is mapped to OCSF model fields:

| Source Field | OCSF Field Path | Description | Data Type | Logic |
|--------------|-----------------|-------------|-----------|-------|
| `static: 2` | `activity_id` | OCSF activity ID, always 2 for Collect | `integer` | Static value |
| `static: Collect` | `activity_name` | OCSF activity name | `string` | Static value |
| `static: Discovery` | `category_name` | OCSF category name | `string` | Static value |
| `static: 5` | `category_uid` | OCSF category UID | `integer` | Static value |
| `static: Device Inventory Info` | `class_name` | OCSF class name | `string` | Static value |
| `static: 5001` | `class_uid` | OCSF class UID | `integer` | Static value |
| `static: Device Inventory Info: Collect` | `type_name` | OCSF type name | `string` | Static value |
| `static: 500102` | `type_uid` | OCSF type UID | `integer` | Static value |
| `static: Informational` | `severity` | Event severity | `string` | Static value |
| `static: 1` | `severity_id` | OCSF severity ID | `integer` | Static value |
| `static: Google Workspace` | `metadata.product.name` | Source product name | `string` | Static value |
| `static: Google` | `metadata.product.vendor_name` | Source product vendor | `string` | Static value |
| `static: N/A` | `metadata.product.version` | Product version | `string` | Static value |
| `static: 1.6.0` | `metadata.version` | OCSF schema version | `string` | Static value |
| `lastSyncTime` | `time / device.last_seen_time` | Last time the device synced with Google | `timestamp` | Parse ISO-8601 timestamp; convert to Unix epoch float. Without it, device.last_seen_time is omitted and time is createTime, else the collection time |
| `createTime` | `device.created_time` | Import date of a company-owned device | `timestamp` | Parse ISO-8601 timestamp; convert to Unix epoch float; omitted when empty |
| `name` | `device.uid` | Unique Google identifier of the device | `string` | Part after 'devices/' |
| `serialNumber` | `device.uid_alt` | Serial number | `string` | Direct mapping |
| `hostname` | `device.hostname / device.domain` | Short hostname and domain | `string` | Lower case; a fully qualified name is split on its first label. The device is not collected without a usable hostname |
| `deviceType` | `device.type_id / device.type` | OCSF device type | `integer / string` | WINDOWS, MAC_OS, LINUX, CHROME_OS → 2 / Desktop; ANDROID, IOS, GOOGLE_SYNC → 5 / Mobile; otherwise 99 / Other |
| `deviceType` | `device.os.type_id / device.os.type` | Operating system type | `integer / string` | WINDOWS → 100 / windows; MAC_OS → 300 / macos; LINUX → 200 / linux; ANDROID → 201 / android; IOS → 301 / ios; otherwise 99 / other |
| `osVersion` | `device.os.name` | Operating system and version | `string` | Direct mapping |
| `manufacturer` | `device.vendor_name` | Device manufacturer | `string` | Direct mapping |
| `model` | `device.model` | Device model | `string` | Direct mapping |
| `imei` | `device.imei_list[]` | IMEI of a GSM device | `array` | Single-item list; omitted when empty |
| `meid` | `device.meid` | MEID of a CDMA device | `string` | Direct mapping |
| `wifiMacAddresses[]` | `device.network_interfaces[].mac` | Wi-Fi MAC addresses | `string` | One interface of type 2 / Wireless per address |
| `managementState` | `device.is_managed` | Whether the device is managed | `boolean` | APPROVED, BLOCKED → true; PENDING, UNPROVISIONED, WIPING, WIPED → false; otherwise omitted |
| `ownerType` | `device.is_personal` | Whether the device belongs to its user | `boolean` | BYOD → true; COMPANY → false; otherwise omitted |
| `static: compliance / hygiene` | `enrichments[0].name / enrichments[0].value` | Enrichment describing the device hygiene | `string` | Static value |
| `encryptionState` | `enrichments[0].data.Storage_encryption.partitions.full` | Storage encryption | `string` | ENCRYPTED → Enabled; NOT_ENCRYPTED → Disabled; otherwise omitted |
| `deviceUsers.userEmail` | `enrichments[0].data.Users[]` | Users of the device | `array` | Sorted emails from devices.deviceUsers.list, without users whose managementState is WIPING, WIPED or UNENROLLED; omitted when empty |

### OCSF Model Structure

#### Company laptop – OCSF output
Transformed OCSF DeviceOCSFModel for the company laptop sample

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
  "time": 1796117400.0,
  "metadata": {
    "product": {
      "name": "Google Workspace",
      "vendor_name": "Google",
      "version": "N/A"
    },
    "version": "1.6.0"
  },
  "device": {
    "type_id": 2,
    "type": "Desktop",
    "uid": "a1b2c3d4-0000-4000-8000-000000000001",
    "os": {
      "name": "Windows 10.0.22631",
      "type": "windows",
      "type_id": 100
    },
    "hostname": "laptop-jane",
    "created_time": 1736496000.0,
    "domain": "corp.example.com",
    "is_managed": true,
    "is_personal": false,
    "last_seen_time": 1796117400.0,
    "model": "ThinkPad X1",
    "network_interfaces": [
      {
        "mac": "00:00:5e:00:53:01",
        "type": "Wireless",
        "type_id": 2
      }
    ],
    "uid_alt": "PF3ABCDE",
    "vendor_name": "Lenovo"
  },
  "enrichments": [
    {
      "name": "compliance",
      "value": "hygiene",
      "data": {
        "Storage_encryption": {
          "partitions": {
            "full": "Enabled"
          }
        },
        "Users": [
          "jane.doe@example.com"
        ]
      }
    }
  ]
}
```
