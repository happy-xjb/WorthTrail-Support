[HTML](https://worthtrail.app/zh/mcp/tools/access/)

# Agent 变更日志与备份

本页列出「Agent 变更日志与备份」工具的权限、入参、结果和调用示例。 核对版本 v1.4.69。先读[通用权限、结果、错误和重试规则](https://worthtrail.app/zh/mcp/tools/#protocol)。

## 本页工具

- [`get_backup_status`](https://worthtrail.app/zh/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/zh/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/zh/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/zh/mcp/tools/access/#upload_backup)

## `get_backup_status`

读取 · 需开启 Agent 访问并解锁

返回 iCloud 可用性、备份时间、本地修改状态，适用于手动备份检查。

返回字段（按记录类型） · `icloud_account` · `icloud_available` · `changed_since_last_upload`

无输入参数。

### 调用示例 · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

读取 · 需开启 Agent 访问并解锁

返回本设备的 Agent 变更日志和能否撤销的标志。

返回字段（按记录类型） · `changes`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- |
| `limit` | integer 可选 | 默认 20。 maximum = 200 / minimum = 1 |

### 调用示例 · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

写入 · 需开启记录并确认预览

预览撤销一条仍可撤销的变更。成功后不会为撤销再建立一条可撤销记录。

返回字段（按记录类型） · `status` · `preview`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- |
| `change_id` | string 必填 | 从 list_agent_changes 获取。 |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

写入 · 需开启记录并确认预览

预览将本地组合备份到私人 iCloud，检查可用性及较新的云端备份。

返回字段（按记录类型） · `status` · `preview` · `change_id` · `can_undo`

| 参数 | 类型与必填项 | 含义、默认值与限制 |
| --- | --- | --- | --- | --- |
| `confirmation` | string 可选 | 本工具预览返回的确认码。首次请求预览时省略。 |

### 调用示例 · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## 延伸阅读

- [WorthTrail MCP 工具参考](https://worthtrail.app/zh/mcp/tools/)
- [用 MCP 查询资产、预览并录入投资交易](https://worthtrail.app/zh/mcp/)
- [投资记账与 MCP 更新记录](https://worthtrail.app/zh/changelog/)

[前往 App Store 下载](https://apps.apple.com/cn/app/id6777620163)

最后更新 2026-12-11
