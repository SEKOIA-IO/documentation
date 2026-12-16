---
title: Sophos EDR Users OCSF mapping
---

## OCSF Mapping for Sophos EDR Users

**OCSF Class:** `User Inventory Info`

**Class UID:** `5003`

**OCSF Version:** `1.6.0`

## Information Collected

The Sophos EDR Users connector fetches comprehensive information and transforms it into the OCSF (Open Cybersecurity Schema Framework) format for standardized security monitoring and asset management.

### API Response Examples

#### Named user with email
A real directory user with full name and email address

```json
{
  "id": "00000000-0000-0000-0000-000000000001",
  "name": "Alice Martin",
  "firstName": "Alice",
  "lastName": "Martin",
  "email": "alice.martin@example.com",
  "exchangeLogin": "amartin",
  "groups": { "total": 0, "itemsCount": 0, "items": [] },
  "tenant": { "id": "00000000-0000-0000-0000-000000000010" },
  "source": { "type": "custom" },
  "createdAt": "2023-06-16T15:00:56.473Z",
  "updatedAt": "2023-06-16T15:00:56.870Z"
}
```

#### AD domain account
An Active Directory account with short-domain-qualified login (DOMAIN/username format)

```json
{
  "id": "00000000-0000-0000-0000-000000000004",
  "name": "CORPDOMAIN/BC12345678",
  "exchangeLogin": "BC12345678",
  "groups": {
    "total": 1,
    "itemsCount": 1,
    "items": [
      {
        "id": "00000000-0000-0000-0000-000000000021",
        "name": "CORPDOMAIN",
        "displayName": "CORPDOMAIN"
      }
    ]
  },
  "tenant": { "id": "00000000-0000-0000-0000-000000000010" },
  "source": { "type": "active_directory" },
  "createdAt": "2024-01-10T08:00:00.000Z",
  "updatedAt": "2024-01-10T08:00:00.000Z"
}
```

#### Windows local machine account
A local Windows session account bound to a specific machine (COMPUTERNAME\\username format, no email or first/last name)

```json
{
  "id": "00000000-0000-0000-0000-000000000002",
  "name": "DESKTOP-ABC1234\\localuser",
  "groups": { "total": 0, "itemsCount": 0, "items": [] },
  "tenant": { "id": "00000000-0000-0000-0000-000000000010" },
  "source": { "type": "custom" },
  "createdAt": "2025-12-10T12:49:12.371Z",
  "updatedAt": "2025-12-11T12:22:37.223Z"
}
```

#### User with groups
A Sophos directory user that belongs to one or more AD groups

```json
{
  "id": "00000000-0000-0000-0000-000000000003",
  "name": "Bob Dupont",
  "email": "bob.dupont@example.onmicrosoft.com",
  "groups": {
    "total": 1,
    "itemsCount": 1,
    "items": [
      {
        "id": "00000000-0000-0000-0000-000000000020",
        "name": "example.onmicrosoft.com",
        "displayName": "example.onmicrosoft.com"
      }
    ]
  },
  "tenant": { "id": "00000000-0000-0000-0000-000000000010" },
  "source": { "type": "custom" },
  "createdAt": "2023-11-20T09:46:38.886Z"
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
| `static: User Inventory Info` | `class_name` | OCSF class name | `string` | - |
| `static: 5003` | `class_uid` | OCSF class UID | `integer` | - |
| `static: 500302` | `type_uid` | OCSF type UID | `integer` | - |
| `static: User Inventory Info: Collect` | `type_name` | OCSF type name | `string` | - |
| `static: Informational` | `severity` | Event severity | `string` | - |
| `static: 1` | `severity_id` | OCSF severity ID | `integer` | - |
| `static: Sophos EDR` | `metadata.product.name` | Source product name | `string` | - |
| `static: N/A` | `metadata.product.version` | Product version | `string` | - |
| `static: 1.6.0` | `metadata.version` | OCSF schema version | `string` | - |
| `updatedAt (fallback: createdAt, then now)` | `time` | OCSF event timestamp | `timestamp` | Parse ISO-8601 timestamp; convert to Unix epoch float |
| `id` | `user.uid` | Unique Sophos user identifier → OCSF user.uid | `string` | Direct mapping |
| `name` | `user.name` | Display name or domain-qualified login of the user | `string` | Direct mapping |
| `firstName + lastName` | `user.full_name` | Full name constructed from first and last name fields | `string` | Concatenate firstName and lastName with a space when either is present; omitted otherwise |
| `email` | `user.email_addr` | Primary email address of the user | `string` | Direct mapping; omitted when null or empty |
| `name (classification logic)` | `user.type_id / user.type` | OCSF user type — System for local machine accounts, User for real directory entries | `integer / string` | Local machine account: name contains '\\' AND no email AND no firstName AND no lastName<br/>  → UserTypeId.SYSTEM (3) / "System"<br/>  (machine-bound Windows session, not a real directory user)<br/>All other users (named, AD domain):<br/>  → UserTypeId.USER (1) / "User" |
| `name (classification logic)` | `user.account.type_id / user.account.type` | Account type inferred from the name format | `integer / string` | Local machine account (name contains '\\', no email/firstName/lastName):<br/>  → AccountTypeId.WINDOWS_ACCOUNT (2) / "Windows Account"<br/>AD domain account (name contains '/', no email):<br/>  → AccountTypeId.LDAP_ACCOUNT (1) / "LDAP Account"<br/>Otherwise:<br/>  → AccountTypeId.UNKNOWN (0) / "Unknown" |
| `name (part before '\' or '/')` | `user.domain` | Domain prefix extracted from domain-qualified usernames (e.g. CORPDOMAIN from CORPDOMAIN/BC12345678, or DESKTOP-ABC1234 from DESKTOP-ABC1234\\localuser) | `string` | Split name on '\\' or '/' (first occurrence); use left-hand side as domain. Omitted when name has no separator. |
| `exchangeLogin` | `user.uid_alt` | Exchange / AD sAMAccountName used as an alternate user identifier (e.g. BC12345678) | `string` | Direct mapping; omitted when null or empty |
| `groups.items[].id + groups.items[].name` | `user.groups[]` | AD group memberships of the user | `array` | Map each group item to an OCSF Group object (uid=id, name=name or displayName). Groups are fetched via includeGroupIds=true query parameter. |
| `tenant.id` | `user.org.uid / user.org.name` | Sophos tenant → OCSF organization | `string` | Tenant ID is used for both uid and name of the Organization object |
| `updatedAt (or createdAt) per user` | `context.known_users[id]` | Incremental collection checkpoint for change detection | `string` | A full id→timestamp snapshot is persisted at the end of each run. On the next run, users whose timestamp matches the cache are skipped (change-detection). |

### OCSF Model Structure

#### Named user with email – OCSF output
Transformed OCSF UserOCSFModel for a real directory user with exchangeLogin

```json
{
  "activity_id": 2,
  "activity_name": "Collect",
  "category_name": "Discovery",
  "category_uid": 5,
  "class_name": "User Inventory Info",
  "class_uid": 5003,
  "type_name": "User Inventory Info: Collect",
  "type_uid": 500302,
  "severity": "Informational",
  "severity_id": 1,
  "time": 1686927656.87,
  "metadata": {
    "product": { "name": "Sophos EDR", "version": "N/A" },
    "version": "1.6.0"
  },
  "user": {
    "uid": "00000000-0000-0000-0000-000000000001",
    "name": "Alice Martin",
    "full_name": "Alice Martin",
    "email_addr": "alice.martin@example.com",
    "uid_alt": "amartin",
    "type_id": 1,
    "type": "User",
    "domain": null,
    "account": {
      "name": "Alice Martin",
      "type_id": 0,
      "type": "Unknown",
      "uid": "00000000-0000-0000-0000-000000000001"
    },
    "groups": null,
    "org": {
      "uid": "00000000-0000-0000-0000-000000000010",
      "name": "00000000-0000-0000-0000-000000000010"
    }
  }
}
```

#### AD domain account – OCSF output
Transformed OCSF UserOCSFModel for an Active Directory domain account

```json
{
  "activity_id": 2,
  "activity_name": "Collect",
  "category_name": "Discovery",
  "category_uid": 5,
  "class_name": "User Inventory Info",
  "class_uid": 5003,
  "type_name": "User Inventory Info: Collect",
  "type_uid": 500302,
  "severity": "Informational",
  "severity_id": 1,
  "time": 1704873600.0,
  "metadata": {
    "product": { "name": "Sophos EDR", "version": "N/A" },
    "version": "1.6.0"
  },
  "user": {
    "uid": "00000000-0000-0000-0000-000000000004",
    "name": "CORPDOMAIN/BC12345678",
    "full_name": null,
    "email_addr": null,
    "uid_alt": "BC12345678",
    "type_id": 1,
    "type": "User",
    "domain": "CORPDOMAIN",
    "account": {
      "name": "CORPDOMAIN/BC12345678",
      "type_id": 1,
      "type": "LDAP Account",
      "uid": "00000000-0000-0000-0000-000000000004"
    },
    "groups": [
      { "uid": "00000000-0000-0000-0000-000000000021", "name": "CORPDOMAIN" }
    ],
    "org": {
      "uid": "00000000-0000-0000-0000-000000000010",
      "name": "00000000-0000-0000-0000-000000000010"
    }
  }
}
```

#### Windows local machine account – OCSF output
Transformed OCSF UserOCSFModel for a local Windows session account

```json
{
  "activity_id": 2,
  "activity_name": "Collect",
  "category_name": "Discovery",
  "category_uid": 5,
  "class_name": "User Inventory Info",
  "class_uid": 5003,
  "type_name": "User Inventory Info: Collect",
  "type_uid": 500302,
  "severity": "Informational",
  "severity_id": 1,
  "time": 1733914957.0,
  "metadata": {
    "product": { "name": "Sophos EDR", "version": "N/A" },
    "version": "1.6.0"
  },
  "user": {
    "uid": "00000000-0000-0000-0000-000000000002",
    "name": "DESKTOP-ABC1234\\localuser",
    "full_name": null,
    "email_addr": null,
    "uid_alt": null,
    "type_id": 3,
    "type": "System",
    "domain": "DESKTOP-ABC1234",
    "account": {
      "name": "DESKTOP-ABC1234\\localuser",
      "type_id": 2,
      "type": "Windows Account",
      "uid": "00000000-0000-0000-0000-000000000002"
    },
    "groups": null,
    "org": {
      "uid": "00000000-0000-0000-0000-000000000010",
      "name": "00000000-0000-0000-0000-000000000010"
    }
  }
}
```
