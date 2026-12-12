[HTML](https://worthtrail.app/ko/mcp/tools/access/)

# Agent 변경 기록 및 백업

'Agent 변경 기록 및 백업' 도구의 권한, 입력 인수, 결과 및 호출 예시. v1.4.69 기준으로 검증됨. [공통 권한, 응답, 오류 및 재시도 규칙](https://worthtrail.app/ko/mcp/tools/#protocol)을 먼저 확인하세요.

## 이 페이지의 도구

- [`get_backup_status`](https://worthtrail.app/ko/mcp/tools/access/#get_backup_status)
- [`list_agent_changes`](https://worthtrail.app/ko/mcp/tools/access/#list_agent_changes)
- [`undo_agent_change`](https://worthtrail.app/ko/mcp/tools/access/#undo_agent_change)
- [`upload_backup`](https://worthtrail.app/ko/mcp/tools/access/#upload_backup)

## `get_backup_status`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

수동 백업용 iCloud 사용 가능 여부, 백업 시각 및 로컬 변경 상태를 반환합니다.

반환 필드(해당 시) · `icloud_account` · `icloud_available` · `changed_since_last_upload`

인수 없음.

### 호출 예시 · tools/call

````
{
  "name": "get_backup_status",
  "arguments": {}
}
````

## `list_agent_changes`

읽기 · Agent Access 활성화 및 앱 잠금 해제 시

최근 로컬 Agent 변경 기록과 실행 취소 가능 여부를 반환합니다.

반환 필드(해당 시) · `changes`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `limit` | integer 선택 | 기본값은 20. maximum = 200 / minimum = 1 |

### 호출 예시 · tools/call

````
{
  "name": "list_agent_changes",
  "arguments": {
    "limit": 10
  }
}
````

## `undo_agent_change`

쓰기 · 기록 권한 및 미리보기 확인 필요

취소 가능한 변경의 실행 취소를 미리봅니다. 취소 작업 자체는 새로운 취소 가능 로그를 생성하지 않습니다.

반환 필드(해당 시) · `status` · `preview`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `change_id` | string 필수 | list_agent_changes에서 가져옵니다. |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "undo_agent_change",
  "arguments": {
    "change_id": "00000000-0000-4000-8000-000000000004"
  }
}
````

## `upload_backup`

쓰기 · 기록 권한 및 미리보기 확인 필요

개인 iCloud 데이터베이스로의 백업 업로드를 미리봅니다. 더 최신 클라우드 백업이 있으면 업로드가 차단될 수 있습니다.

반환 필드(해당 시) · `status` · `preview` · `change_id` · `can_undo`

| 인수 | 유형 및 필수 여부 | 의미, 기본값 및 제약 |
| --- | --- | --- |
| `confirmation` | string 선택 | 이 도구의 미리보기에서 반환된 확인 코드. 미리보기를 요청할 때는 생략합니다. |

### 호출 예시 · tools/call

````
{
  "name": "upload_backup",
  "arguments": {}
}
````

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
