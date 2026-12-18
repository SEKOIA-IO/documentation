---
uuid: e3b58516-d148-495f-bd74-39080c142bbf
name: "OpenCTI"
type: playbook
description: "OpenCTI is an open source platform to store, organize, visualize and share cyber threat intelligence knowledge, structured with the STIX 2.1 standard. This integration provides read-only lookup and enrichment actions on an OpenCTI platform. Requires OpenCTI 6.6 or later (all 7.x releases, including LTS lines)."
---

# OpenCTI

<img src="../../.gitbook/assets/library/opencti.png" alt="OpenCTI" width="150" align="right">

## Configuration

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `base_url` | `string` | HTTPS base URL of the OpenCTI platform, e.g. https://opencti.example.com (without /graphql). Plain HTTP is refused |
| `api_token` | `string` | API token of the OpenCTI user used by Sekoia (Profile > API access) |
| `verify_certificate` | `boolean` | Verify the TLS certificate of the platform |
| `ca_certificate` | `string` | PEM CA certificate for platforms behind an internal PKI (leave empty otherwise) |

## Actions

### Get attack pattern by MITRE ID

Get the OpenCTI attack pattern of a MITRE ATT&CK technique ID (description, platforms, tactics). Returns found: false when unknown.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `mitre_id` | `string` | MITRE ATT&CK technique ID, e.g. T1059 or T1059.001 |
| `include_revoked` | `boolean` | Also match revoked techniques |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `found` | `boolean` | Whether an attack pattern matched |
| `id` | `string` | OpenCTI internal id |
| `standard_id` | `string` | STIX id |
| `entity_type` | `string` | OpenCTI entity type |
| `name` | `['string', 'null']` | Name |
| `description` | `['string', 'null']` |  |
| `aliases` | `['array', 'null']` | Aliases (threats, arsenal, attack patterns...) |
| `x_mitre_id` | `['string', 'null']` |  |
| `x_mitre_platforms` | `['array', 'null']` |  |
| `x_mitre_detection` | `['string', 'null']` |  |
| `confidence` | `['integer', 'null']` |  |
| `revoked` | `boolean` |  |
| `created` | `['string', 'null']` |  |
| `modified` | `['string', 'null']` |  |
| `created_at` | `string` |  |
| `updated_at` | `string` |  |
| `createdBy` | `['object', 'null']` | Author {id, name, entity_type} |
| `createdById` | `['string', 'null']` |  |
| `objectMarking` | `array` | Markings {id, definition_type, definition} |
| `objectMarkingIds` | `array` |  |
| `objectLabel` | `array` | Labels {id, value} |
| `objectLabelIds` | `array` |  |
| `externalReferences` | `array` | External references {id, source_name, url, external_id} |
| `externalReferencesIds` | `array` |  |
| `killChainPhases` | `array` | Tactics {id, kill_chain_name, phase_name, x_opencti_order} |
| `killChainPhasesIds` | `array` |  |

### Get entity by name or alias

Get the OpenCTI entity (threat actor, intrusion set, malware, tool, report, organization, sector, country... any STIX domain object) whose name or one of its aliases equals the value (case-insensitive). When several entities match, the first one is returned (no ordering): restrict types to choose. Returns found: false when unknown.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `name` | `string` | Name or alias to look up (exact, case-insensitive) |
| `types` | `array` | Restrict to these exact OpenCTI entity types (default: every STIX domain object type), e.g. Intrusion-Set, Threat-Actor-Group, Malware, Tool, Campaign, Report, Organization, Sector, Country, Vulnerability. Restrict them when a name exists under several types (e.g. an Intrusion-Set and a Threat-Actor-Group) |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `found` | `boolean` | Whether an entity matched |
| `matched_on` | `string` | Field that matched: name (representative name of the entity), aliases or x_opencti_aliases |
| `id` | `string` | OpenCTI internal id |
| `standard_id` | `string` | STIX id |
| `entity_type` | `string` | OpenCTI entity type |
| `parent_types` | `array` |  |
| `representative` | `object` | Display name {main, secondary} |
| `name` | `['string', 'null']` | Name (absent for notes, opinions and observed data) |
| `description` | `['string', 'null']` |  |
| `aliases` | `['array', 'null']` | Aliases (threats, arsenal, attack patterns...) |
| `x_opencti_aliases` | `['array', 'null']` | Aliases (identities, locations, vulnerabilities, courses of action) |
| `identity_class` | `['string', 'null']` |  |
| `x_mitre_id` | `['string', 'null']` |  |
| `report_types` | `['array', 'null']` | Report types (reports) |
| `published` | `['string', 'null']` | Publication date (reports) |
| `context` | `['string', 'null']` | Context (groupings) |
| `attribute_abstract` | `['string', 'null']` | Abstract (notes) |
| `content` | `['string', 'null']` | Content (notes) |
| `note_types` | `['array', 'null']` | Note types (notes) |
| `opinion` | `['string', 'null']` | Opinion (opinions) |
| `explanation` | `['string', 'null']` | Explanation (opinions) |
| `first_observed` | `['string', 'null']` | First observation (observed data) |
| `last_observed` | `['string', 'null']` | Last observation (observed data) |
| `number_observed` | `['integer', 'null']` | Number of observations (observed data) |
| `pattern_type` | `['string', 'null']` | Pattern type (indicators) |
| `pattern` | `['string', 'null']` | Pattern (indicators) |
| `result_name` | `['string', 'null']` | Result name (malware analyses) |
| `product` | `['string', 'null']` | Analysis product (malware analyses) |
| `confidence` | `['integer', 'null']` |  |
| `revoked` | `boolean` |  |
| `created` | `['string', 'null']` |  |
| `modified` | `['string', 'null']` |  |
| `created_at` | `string` |  |
| `updated_at` | `string` |  |
| `createdBy` | `['object', 'null']` | Author {id, name, entity_type} |
| `createdById` | `['string', 'null']` |  |
| `objectMarking` | `array` | Markings {id, definition_type, definition} |
| `objectMarkingIds` | `array` |  |
| `objectLabel` | `array` | Labels {id, value} |
| `objectLabelIds` | `array` |  |
| `externalReferences` | `array` | External references {id, source_name, url, external_id} |
| `externalReferencesIds` | `array` |  |

### Get observable exact match

Get the OpenCTI observable whose value, file name, hash or other key equals the input (exact, case-insensitive), with its score, labels, markings and linked indicators. When several observables match, the first one is returned (no ordering): restrict observable_types to choose. Returns found: false when unknown.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `value` | `string` | Observable value, file name or hash |
| `match_key` | `string` | OpenCTI filter key to match. auto (default): hex string of 32/40/64/128 characters -> hashes.MD5/SHA-1/SHA-256/SHA-512, otherwise value. value: IP, domain, URL, email... name: file name. hashes.MD5, hashes.SHA-1, hashes.SHA-256, hashes.SHA-512: file / artifact hash. Any other observable attribute is accepted, e.g. number (Autonomous-System), account_login (User-Account), path (Directory), attribute_key (Windows-Registry-Key) |
| `observable_types` | `array` | Restrict to these exact OpenCTI observable types, e.g. IPv4-Addr, IPv6-Addr, Domain-Name, Hostname, Url, Email-Addr, Mac-Addr, StixFile (not File), Artifact, Autonomous-System, User-Agent, Cryptocurrency-Wallet. OpenCTI does not reject unknown types: a typo (e.g. File) gives found: false, without error |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `found` | `boolean` | Whether an observable matched |
| `id` | `string` | OpenCTI internal id |
| `standard_id` | `string` | STIX id |
| `entity_type` | `string` | OpenCTI entity type |
| `name` | `['string', 'null']` | File name (StixFile observables) |
| `x_opencti_score` | `['integer', 'null']` |  |
| `created_at` | `string` |  |
| `updated_at` | `string` |  |
| `observable_value` | `['string', 'null']` |  |
| `x_opencti_description` | `['string', 'null']` |  |
| `hashes` | `['array', 'null']` | Hashes {algorithm, hash} (StixFile, Artifact) |
| `size` | `['integer', 'null']` |  |
| `mime_type` | `['string', 'null']` |  |
| `createdBy` | `['object', 'null']` | Author {id, name, entity_type} |
| `createdById` | `['string', 'null']` |  |
| `objectMarking` | `array` | Markings {id, definition_type, definition} |
| `objectMarkingIds` | `array` |  |
| `objectLabel` | `array` | Labels {id, value} |
| `objectLabelIds` | `array` |  |
| `externalReferences` | `array` | External references {id, source_name, url, external_id} |
| `externalReferencesIds` | `array` |  |
| `indicators` | `array` | Up to 10 linked indicators {id, name, pattern, pattern_type, x_opencti_score, valid_until, revoked} |
| `indicatorsIds` | `array` |  |

### List indicators

List OpenCTI indicators, most recent first by default, with optional filters. Bounded by limit; pass next_cursor as after to continue.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `search` | `string` | Full-text search (name, pattern, description...) |
| `pattern_types` | `array` | Pattern types, e.g. stix, pcre, sigma, snort, suricata, yara, tanium-signal, spl, eql, shodan |
| `main_observable_types` | `array` | Main observable types (exact OpenCTI types), e.g. IPv4-Addr, IPv6-Addr, Domain-Name, Hostname, Url, Email-Addr, StixFile |
| `min_score` | `integer` | Minimum OpenCTI score (0-100) |
| `created_after` | `string` | Only indicators created in OpenCTI at or after this date (ISO 8601) |
| `include_revoked` | `boolean` | Include revoked indicators |
| `filters` | `object` | Advanced: raw OpenCTI FilterGroup {"mode": "and"\|"or", "filters": [{"key", "values", "operator", "mode"}], "filterGroups": [...]}, combined with the other arguments by AND. See https://docs.opencti.io/latest/reference/filters/ |
| `order_by` | `string` | Sort field |
| `order_mode` | `string` | Sort order |
| `limit` | `integer` | Maximum number of indicators returned (1-1000) |
| `after` | `string` | Cursor returned as next_cursor by a previous run, to get the next items |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `items` | `array` | Indicators |
| `total` | `['integer', 'null']` | Number of matches in OpenCTI (not only those returned) |
| `has_more` | `boolean` | Whether more matches exist beyond the limit |
| `next_cursor` | `['string', 'null']` | Cursor to pass as `after` to get the next items |

### List marking definitions

List the OpenCTI marking definitions (TLP, PAP, statements...) with their ids, e.g. to use them in filters.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `definition_types` | `array` | Definition types, e.g. TLP, PAP, statement |
| `limit` | `integer` | Maximum number of marking definitions returned (1-1000) |
| `after` | `string` | Cursor returned as next_cursor by a previous run, to get the next items |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `items` | `array` | Marking definitions |
| `total` | `['integer', 'null']` | Number of matches in OpenCTI (not only those returned) |
| `has_more` | `boolean` | Whether more matches exist beyond the limit |
| `next_cursor` | `['string', 'null']` | Cursor to pass as `after` to get the next items |

### List reports

List OpenCTI reports, most recently published first by default, with optional filters. Contained objects are not returned.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `search` | `string` | Full-text search |
| `report_types` | `array` | Report types, e.g. threat-report, internal-report |
| `published_after` | `string` | Published at or after this date (ISO 8601) |
| `published_before` | `string` | Published at or before this date (ISO 8601) |
| `filters` | `object` | Advanced: raw OpenCTI FilterGroup {"mode": "and"\|"or", "filters": [{"key", "values", "operator", "mode"}], "filterGroups": [...]}, combined with the other arguments by AND. See https://docs.opencti.io/latest/reference/filters/ |
| `order_by` | `string` | Sort field |
| `order_mode` | `string` | Sort order |
| `limit` | `integer` | Maximum number of reports returned (1-1000) |
| `after` | `string` | Cursor returned as next_cursor by a previous run, to get the next items |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `items` | `array` | Reports |
| `total` | `['integer', 'null']` | Number of matches in OpenCTI (not only those returned) |
| `has_more` | `boolean` | Whether more matches exist beyond the limit |
| `next_cursor` | `['string', 'null']` | Cursor to pass as `after` to get the next items |

### Search observables

Full-text search of OpenCTI observables, best matches first. Returns several observables.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `search` | `string` | Search keyword(s) |
| `observable_types` | `array` | Restrict to these exact OpenCTI observable types, e.g. IPv4-Addr, IPv6-Addr, Domain-Name, Hostname, Url, Email-Addr, Mac-Addr, StixFile (not File), Artifact, Autonomous-System, User-Agent, Cryptocurrency-Wallet. Unknown types are ignored by OpenCTI, which then searches every observable type |
| `filters` | `object` | Advanced: raw OpenCTI FilterGroup {"mode": "and"\|"or", "filters": [{"key", "values", "operator", "mode"}], "filterGroups": [...]}, combined with the other arguments by AND. See https://docs.opencti.io/latest/reference/filters/ |
| `limit` | `integer` | Maximum number of observables returned (1-1000) |
| `after` | `string` | Cursor returned as next_cursor by a previous run, to get the next items |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `items` | `array` | Observables |
| `total` | `['integer', 'null']` | Number of matches in OpenCTI (not only those returned) |
| `has_more` | `boolean` | Whether more matches exist beyond the limit |
| `next_cursor` | `['string', 'null']` | Cursor to pass as `after` to get the next items |

## Set up

## Configuration

### Requirements

This integration requires **OpenCTI 6.6 or later** (all 7.x releases, including LTS lines, are supported).
On older platforms the actions fail with *Incompatible OpenCTI version: this integration requires OpenCTI 6.6 or later*.

All the actions are **read-only**: they never create or modify anything in OpenCTI.

### Create the API token

All the steps are done as an OpenCTI administrator, in *Settings → Security*.

1. **Create a role.** In *Roles*, click **Create Role** and give it a name.

   ![Creating a role in OpenCTI](../../.gitbook/assets/library/setup/opencti/create_role.png)

   Open the role, click **Update**, and in the **Capabilities** tab tick these capabilities, and no other:
   - **Access knowledge** (`KNOWLEDGE`)
   - **API usage with authorization header → Allow token usage** (`APIACCESS_USETOKEN`), on recent 7.x platforms
     where token usage is a capability. Without it, OpenCTI rejects the token and no token can be created.

   ![The Access knowledge capability ticked](../../.gitbook/assets/library/setup/opencti/create_role_access_knowledge.png)
   ![The Allow token usage capability ticked](../../.gitbook/assets/library/setup/opencti/create_role_allow_token.png)

2. **Create a group.** In *Groups*, click **Create Group**, give it a name and a max confidence level.

   ![Creating a group in OpenCTI](../../.gitbook/assets/library/setup/opencti/create_group.png)

   Open the group and click **Update**. In the **Roles** tab, tick the role created above, and only this one.

   ![The role ticked in the Roles tab of the group](../../.gitbook/assets/library/setup/opencti/group_roles.png)

   In the **Markings** tab, tick the allowed markings the playbooks need (see *Markings* below): here `TLP:CLEAR`,
   `TLP:GREEN` and the MITRE ATT&CK statement. Keep *Default Membership* to *No*.

   ![Allowed markings of the group, including the MITRE ATT&CK statement](../../.gitbook/assets/library/setup/opencti/group_markings.png)

3. **Create the user.** In *Users*, click **Create User** and switch on **This user is a service account**
   (recommended: it has no password and nobody can log in with it). Give it a name (for example `sekoia-playbooks`)
   and an email address, then create it.

   ![Creating a service account in OpenCTI](../../.gitbook/assets/library/setup/opencti/create_user.png)

   Unless the default groups assignation is prevented, OpenCTI also adds the user to the default groups, which would
   give it their rights. Open the user, click **Update** and, in the **Groups** tab, tick the group created above
   and untick every other group (including *Default*).

   ![The service account in the Sekoia.io group only](../../.gitbook/assets/library/setup/opencti/user_group.png)

4. **Generate the token.** Open the user and, next to *API Tokens*, click **+ Generate Token**. Give the token a name
   and a **Duration** (*Unlimited*, or an expiration date if you rotate tokens), click **Generate**, and copy the
   token: it is shown only once.

   ![Generating an API token for the service account](../../.gitbook/assets/library/setup/opencti/generate_token_2.png)

If you use a regular user with a password instead of a service account, the user can also generate the token
themselves in *Profile → API access*.

#### Markings

OpenCTI filters every answer with the markings and the organization sharing of the user: an object the user is not
allowed to see is reported as *not found* (`found: false`) or is missing from lists. In the group of the user, allow
the markings of the data the playbooks need:

- the TLP / PAP levels, e.g. up to `TLP:AMBER`;
- the **statement** markings of the sources you rely on. In particular, the MITRE ATT&CK data imported by the MITRE
  connector is marked with the *"Copyright … The MITRE Corporation"* statement, not with a TLP: without it, *Get attack
  pattern by MITRE ID* never finds anything and MITRE threat actors, malware and tools are not found either.

*List marking definitions* returns every marking definition of the platform, as the OpenCTI API does, including
those the user is not allowed to see on objects.

### Account fields

| Field | Description |
| --- | --- |
| `base_url` | HTTPS base URL of the platform, e.g. `https://opencti.example.com` — **without** `/graphql`. Plain `http://` URLs are refused: they would expose the API token |
| `api_token` | API token of the dedicated user |
| `verify_certificate` | Verify the TLS certificate of the platform (default: enabled). Disable only for tests |
| `ca_certificate` | For a platform behind an internal PKI: paste the PEM certificate of the CA (`-----BEGIN CERTIFICATE-----…`). Leave empty otherwise |

### Results and pagination

- **List actions** (*List indicators*, *List reports*, *Search observables*, *List marking definitions*) return:
  - `items`: the objects
  - `total`: the number of matches in OpenCTI (not only those returned)
  - `has_more`: whether more matches exist beyond `limit`
  - `next_cursor`: pass it as the `after` argument of the same action to get the next items
- `limit` defaults to 100 (500 for *List marking definitions*), maximum 1000.
- Pages are not a snapshot: OpenCTI's API cannot freeze a result set between requests. If objects are created,
  deleted or change their sort field (e.g. `updated_at`, score) while you page through them, an object can be
  missed or returned twice, and `total` can differ from what you get. For a complete pass, sort on a field that
  does not change (e.g. `created_at`) and deduplicate on `id`.
- **Get actions** (*Get observable exact match*, *Get entity by name or alias*, *Get attack pattern by MITRE ID*)
  return `found` plus, when found, the fields of the object at the top level (raw OpenCTI field names such as
  `x_opencti_score`, `objectMarking`, `createdBy`). When nothing matches, the result is exactly `{"found": false}`.
- *Get observable exact match* returns **one** observable; *Search observables* returns **several**.
- When several objects match a Get action, the **first** one is returned, without ordering (as pycti `read()`): e.g.
  *APT28* as both an Intrusion-Set and a Threat-Actor-Group, or a value shared by a Domain-Name and a Hostname.
  Restrict `types` / `observable_types` to choose.
- Types (`types`, `observable_types`) are exact OpenCTI entity types (`StixFile`, not `File`). OpenCTI silently ignores
  unknown observable types: a typo gives `found: false`, or a search over every observable type.
- *Get observable exact match* matches on `value` (IP, domain, URL, email…), `name` (file name) or a hash by default
  (`match_key: auto`), and accepts any other observable attribute as `match_key`, e.g. `number` (Autonomous-System),
  `account_login` (User-Account), `path` (Directory).

### Advanced `filters` argument

*List indicators*, *List reports* and *Search observables* accept an optional raw OpenCTI **FilterGroup**, combined
with the other arguments by AND:

```json
{"mode": "and"|"or", "filters": [{"key": "<attribute>", "values": [...], "operator": "<op>", "mode": "and"|"or"}], "filterGroups": [<nested FilterGroup>, ...]}
```

- `mode`, `filters` and `filterGroups` are all required (`filters` and `filterGroups` may be empty lists).
- In a filter, `operator` defaults to `eq` and `mode` (between its values) defaults to `or`.
- Operators: `eq`, `not_eq`, `lt`, `lte`, `gt`, `gte`, `contains`, `not_contains`, `starts_with`, `not_starts_with`,
  `ends_with`, `not_ends_with`, `nil`, `not_nil`, `search`, `wildcard`, `within`.
- Matching with `eq` is case-insensitive.
- Common keys: `objectLabel` and `objectMarking` (take OpenCTI **ids**, e.g. from *List marking definitions*),
  `createdBy` (id), `confidence`, `x_opencti_score`, `created_at`, `updated_at`, `revoked`, `entity_type`.

Example — indicators with a given label, created by a given organization, and with a score ≥ 60 **or** detection
enabled:

```json
{
  "mode": "and",
  "filters": [
    {"key": "objectLabel", "values": ["<label-id>"]},
    {"key": "createdBy", "values": ["<organization-id>"]}
  ],
  "filterGroups": [
    {"mode": "or",
     "filters": [
       {"key": "x_opencti_score", "values": ["60"], "operator": "gte"},
       {"key": "x_opencti_detection", "values": ["true"]}
     ],
     "filterGroups": []}
  ]
}
```

An empty object `{}` means no filter. Up to 10 levels of nested `filterGroups` are accepted below the root group.

Errors: a malformed object at any level, including a field other than `mode` / `filters` / `filterGroups` in a group
or `key` / `values` / `operator` / `mode` in a filter, fails before any request with *Invalid filters: expected an
OpenCTI FilterGroup {mode, filters, filterGroups}*; an unknown filter key or operator fails with the OpenCTI message
(e.g. `OpenCTI API error FUNCTIONAL_ERROR: …`).

Reference: <https://docs.opencti.io/latest/reference/filters/>

### Troubleshooting

| Error | Fix |
| --- | --- |
| *Authentication to OpenCTI failed: check the API token and that the user's role allows API token usage* | The token is invalid, expired or revoked: generate a new token for the user (open the user → *API Tokens* → **+ Generate Token**, see step 4; a token is shown only once), or copy it from *Profile → API access* for a regular user. On recent 7.x, also check that the user's role has **Allow token usage** |
| *The OpenCTI user is not allowed to perform this request* | Give the user a role with the **Access knowledge** capability |
| *TLS verification failed for …* | Paste the CA certificate in `ca_certificate`, or (tests only) disable `verify_certificate` |
| *Unable to reach OpenCTI at …* | Check the URL and that the platform is reachable from Sekoia.io |
| *Incompatible OpenCTI version: this integration requires OpenCTI 6.6 or later* | Upgrade the platform to 6.6 or later |
| *OpenCTI returned an HTTP error (status …): …* | The platform, or a proxy in front of it, refused the request. 502 / 503 / 504: the platform is down or overloaded (the request was already retried 3 times). 429: rate limited, retry later. 413: lower `limit` |
| *OpenCTI at … returned an answer that is not JSON* | `base_url` points to something other than the OpenCTI API, e.g. a login page of a proxy: use the platform URL, without `/graphql` |
| *Invalid request or answer from OpenCTI at … (InvalidHeader)* | The API token contains an invalid character, e.g. a line break in the middle: paste it again. Leading and trailing spaces and line breaks are removed automatically |


## Extra

Module **`OpenCTI` v1.0.1**