
### Raw Events Samples

In this section, you will find examples of raw logs as generated natively by the source. These examples are provided to help integrators understand the data format before ingestion into Sekoia.io. It is crucial for setting up the correct parsing stages and ensuring that all relevant information is captured.


{% tabs %}
{% tab title="event_01" %}
```json
[categoryId=0 instanceId=31000 param1="0" param2="0" param3="0" param4="0" ChangesXML="<changes><object><property internal="SyslogReportingEnabled" type="Boolean"><old>False</old><new>True</new></property><property internal="SyslogReportingHost" type="String"><old /><new>logconcentrator.example.org</new></property><property internal="SyslogReportingPort" type="Integer"><old /><new>20517</new></property><property internal="SyslogReportingProtocol" type="SyslogProtocol"><old /><new>Tcp</new></property><property internal="SyslogReportingCertificateThumbprint" type="String"><old /><new></new></property></object></changes>" UserName="example.com\jdoe" Version="1" Description="Backup server general options have been changed"]
```
{% endtab %}
{% tab title="event_02" %}
```json
[categoryId=0 instanceId=31000 param1="0" param2="0" param3="0" param4="0" ChangesXML="<changes><object /></changes>" UserName="example.com\jdoe" Version="1" Description="Backup server general options have been changed"]
```
{% endtab %}
{% tab title="event_03" %}
```json
[categoryId=0 instanceId=25300 CredentialsId="11111111-2222-4333-4444-555555555555" AccountName="example.com\jdoe" param3="0" param4="0" param5="0" UserName="example.com\jdoe" UserFullInfo="<ModifiedUserInfo fullName="example.com\jdoe" loginType="0" />" Version="1" Description="Credentials example.com\jdoe have been added"]
```
{% endtab %}
{% tab title="event_04" %}
```json
[categoryId=0 instanceId=23010 JobID="11111111-2222-4333-4444-555555555555" JobType="12003" Platform="6" JobName="Agent Backup Job 1" ChangesXML="<changes><object id="11111111-2222-4333-4444-555555555555" /></changes>" param6="MyMachine\jdoe" Version="1" Description="Agent Backup job 'Agent Backup Job 1' has been created."]
```
{% endtab %}
{% tab title="event_05" %}
```json
[categoryId=0 instanceId=23110 JobID="11111111-2222-4333-4444-555555555555" JobType="12003" Platform="N\A" JobName="Agent Backup Job 1" ChangesXML="<changes><object id="11111111-2222-4333-4444-555555555555" /></changes>" UserName="example.com\jdoe" Version="1" Description="'1' objects has been created for 'Agent Backup Job 1'."]
```
{% endtab %}
{% tab title="event_06" %}
```json
[categoryId=0 instanceId=710 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12003" Platform="6" Flags="1" Version="1" Description="Agent Backup job 'Agent Backup Job 1' has been started by user .\SYSTEM."]
```
{% endtab %}
{% tab title="event_07" %}
```json
[categoryId=0 instanceId=810 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12005" Flags="0" Version="1" Description="Rescan job 'Rescan of Agent Backup Job 1' has been started."]
```
{% endtab %}
{% tab title="event_08" %}
```json
[categoryId=0 instanceId=32900 param1="0" HostName="127.0.0.1" ComponentDisplayName="Veeam Agent for Windows" Result="True" IsInstallOrUpgrade="True" Version="1" Description="Component [Veeam Agent for Windows] on the host [127.0.0.1] has been updated"]
```
{% endtab %}
{% tab title="event_09" %}
```json
[categoryId=0 instanceId=23010 JobID="11111111-2222-4333-4444-555555555555" JobType="12000" Platform="6" JobName="Agent Backup Job 1 - 127.0.0.1" ChangesXML="<changes><object id="11111111-2222-4333-4444-555555555555" /></changes>" param6="SYSTEM" Version="1" Description="Agent Backup job 'Agent Backup Job 1 - 127.0.0.1' has been created."]
```
{% endtab %}
{% tab title="event_10" %}
```json
[categoryId=0 instanceId=110 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12000" Platform="6" Flags="1" Version="1" Description="Agent Backup job 'Agent Backup Job 1 - 127.0.0.1' has been started by user NT AUTHORITY\SYSTEM."]
```
{% endtab %}
{% tab title="event_11" %}
```json
[categoryId=0 instanceId=890 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" Result="0" JobType="12005" WillBeRetried="False" Version="1" Description="The Rescan job 'Rescan of Agent Backup Job 1' has finished with Success state."]
```
{% endtab %}
{% tab title="event_12" %}
```json
[categoryId=0 instanceId=42290 param1="0" param2="0" param3="0" param4="0" ChangesXML="<changes><object><property internal="IsEnabledInlineScanning" type="Boolean"><old>False</old><new>True</new></property><property internal="InlineScanningSensitivity" type="ERansomwareScanningSensitivity"><old /><new>Normal</new></property></object></changes>" UserName="example.com\jdoe" Version="1" Description="Malware detection settings have been changed."]
```
{% endtab %}
{% tab title="event_13" %}
```json
[categoryId=0 instanceId=10010 OibID="11111111-2222-4333-4444-555555555555" OriginalOibID="11111111-2222-4333-4444-555555555555" VmRef="11111111-2222-4333-4444-555555555555" VmName="127.0.0.1" ServerName="This server" DateTime="12/19/2023 10:35:56" IsCorrupted="False" Platform="6" StorageSize="35864576" RepositoryID="11111111-2222-4333-4444-555555555555" IsFull="True" Version="1" Description="VM '127.0.0.1' restore point has been created."]
```
{% endtab %}
{% tab title="event_14" %}
```json
[categoryId=0 instanceId=150 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12000" TaskSessionID="11111111-2222-4333-4444-555555555555" OibID="11111111-2222-4333-4444-555555555555" OriginalOibID="11111111-2222-4333-4444-555555555555" CreationTime="12/19/2023 10:35:56" Status="5" SourceHostName="MyMachine" VmRef="11111111-2222-4333-4444-555555555555" VmName="127.0.0.1" TransferredGb="0.031" Platform="6" IsEntry="False" Version="1" Description="VM 127.0.0.1 task has finished with 'InProgress' state."]
```
{% endtab %}
{% tab title="event_15" %}
```json
[categoryId=0 instanceId=790 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" param3="0" JobType="12003" Platform="6" WillBeRetried="False" Version="1" Description="Agent Backup job 'Agent Backup Job 1' finished with Success. All objects have been backed up successfully."]
```
{% endtab %}
{% tab title="event_16" %}
```json
[categoryId=0 instanceId=810 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12005" Flags="0" Version="1" Description="Rescan job 'Rescan of 127.0.0.1' has been started."]
```
{% endtab %}
{% tab title="event_17" %}
```json
[categoryId=0 instanceId=890 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" Result="0" JobType="12005" WillBeRetried="False" Version="1" Description="The Rescan job 'Rescan of 127.0.0.1' has finished with Success state."]
```
{% endtab %}
{% tab title="event_18" %}
```json
[categoryId=0 instanceId=29100 ProtectionGroupID="11111111-2222-4333-4444-555555555555" ProtectionGroupName="Protection Group 1" UserName="example.com\jdoe" Version="1" Description="Protection Group Protection Group 1 has been added."]
```
{% endtab %}
{% tab title="event_19" %}
```json
[categoryId=0 instanceId=810 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12005" Flags="1" Version="1" Description="Rescan job 'Rescan of Protection Group 1' has been started by user MyMachine\jdoe."]
```
{% endtab %}
{% tab title="event_20" %}
```json
[categoryId=0 instanceId=890 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" Result="0" JobType="12005" WillBeRetried="False" Version="1" Description="The Rescan job 'Rescan of Protection Group 1' has finished with Success state."]
```
{% endtab %}
{% tab title="event_21" %}
```json
[categoryId=0 instanceId=710 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12003" Platform="6" Flags="0" Version="1" Description="Agent Backup job 'Agent Backup Job 1' has been started."]
```
{% endtab %}
{% tab title="event_22" %}
```json
[categoryId=0 instanceId=110 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" JobType="12000" Platform="6" Flags="0" Version="1" Description="Agent Backup job 'Agent Backup Job 1 - 127.0.0.1' has been started."]
```
{% endtab %}
{% tab title="event_23" %}
```json
[categoryId=0 instanceId=790 JobSessionID="11111111-2222-4333-4444-555555555555" JobID="11111111-2222-4333-4444-555555555555" param3="0" JobType="12003" Platform="6" WillBeRetried="True" Version="1" Description="Agent Backup job 'Agent Backup Job 1' finished with Success. All objects have been backed up successfully."]
```
{% endtab %}
{% tab title="event_24" %}
```json
[categoryId=0 instanceId=10050 OibID="11111111-2222-4333-4444-555555555555" OriginalOibID="11111111-2222-4333-4444-555555555555" VmRef="11111111-2222-4333-4444-555555555555" VmName="127.0.0.1" ServerName="This server" DateTime="12/22/2023 15:27:59" IsCorrupted="False" Platform="6" StorageSize="53710848" RepositoryID="11111111-2222-4333-4444-555555555555" IsFull="False" Version="1" Description="Restore point for VM '127.0.0.1' has been removed by user example.com\jdoe."]
```
{% endtab %}
{% tab title="event_25" %}
```json
[categoryId=0 instanceId=111111 JobID="000000000-0000000000-000000000-000000000" JobType="0" Platform="N\A" JobName="TEST_BACKUP" ChangesXML="11111232323(BDD_TEST_01)" UserName="example.com\Administrator" VbrHostName="example.com" VbrVersion="1.2.3.4" Version="1" Description="'1' objects has been deleted for 'TEST_BACKUP'."]
```
{% endtab %}
{% tab title="event_26" %}
```json
{
    "timestamp": "2026-10-23T10:04:01.489837571Z",
    "message": "<14>1 2026-10-23T12:04:01.478959+02:00 veeam-gw01.example.org Veeam_MP - - [origin enterpriseId=\"30001\"] [categoryId=0 instanceId=10010 OibID=\"11111111-2222-4333-8444-555555555555\" OriginalOibID=\"11111111-2222-4333-8444-555555555555\" VmRef=\"vm-123456\" VmName=\"host1.example.org\" ServerName=\"veeam-srv01.example.org\" DateTime=\"10/23/2026 10:01:23\" IsCorrupted=\"False\" Platform=\"0\" StorageSize=\"32706068480\" RepositoryID=\"66666666-7777-4888-9999-aaaaaaaaaaaa\" IsFull=\"True\" VbrHostName=\"veeam-gw01.example.org\" VbrVersion=\"12.3.2.4854\" Version=\"1\" Description=\"VM 'host1.example.org' restore point has been created.\"]"
}
```
{% endtab %}
{% endtabs %}
