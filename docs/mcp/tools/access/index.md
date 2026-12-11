[HTML](https://worthtrail.app/mcp/tools/access/)

# Agent changes and backups

Permissions, inputs, results and example calls for Agent changes and backups. Verified against v1.4.69. Read the [shared permission, response, error and retry rules](https://worthtrail.app/mcp/tools/#protocol).

## Tools on this page

- [`get_backup_status`](https://worthtrail.app/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/mcp/tools/access/#upload_backup)

## `get_backup_status`

Read · Agent Access enabled and app unlocked

Returns iCloud availability, backup timestamps and local change status for the explicit backup action.

Result fields (as applicable) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

No arguments.

### Example call · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

Read · Agent Access enabled and app unlocked

Returns recent local agent changes and their undo eligibility.

Result fields (as applicable) · `changes`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- |
| `limit` | integer Optional | Defaults to 20. maximum = 200 / minimum = 1 |

### Example call · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

Write · recording permission and confirmed preview

Previews undoing an eligible change. The undo itself does not create a new reversible log entry.

Result fields (as applicable) · `status` · `preview`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- |
| `change_id` | string Required | From list_agent_changes. |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

Write · recording permission and confirmed preview

Previews submitting a backup to the private iCloud database. A newer cloud backup can prevent upload.

Result fields (as applicable) · `status` · `preview` · `change_id` · `can_undo`

| Argument | Type and presence | Meaning, defaults and constraints |
| --- | --- | --- | --- | --- |
| `confirmation` | string Optional | The code from this tool's preview. Omit it to get the preview. |

### Example call · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## Related guides

- [WorthTrail MCP tool reference](https://worthtrail.app/mcp/tools/)
- [Read your portfolio and record investment transactions with MCP](https://worthtrail.app/mcp/)
- [Investment tracking and MCP release history](https://worthtrail.app/changelog/)

[Download on the App Store](https://apps.apple.com/app/id6777620163)

Updated 2026-12-11
