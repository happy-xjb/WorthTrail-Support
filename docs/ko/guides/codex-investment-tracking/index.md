[HTML](https://worthtrail.app/ko/guides/codex-investment-tracking/)

# Codex로 주식과 펀드 거래 기록하기

로컬 Codex 클라이언트는 Streamable HTTP를 통해 WorthTrail을 읽고 거래 항목을 준비할 수 있습니다. Mac 루프백 또는 iPhone/iPad의 활성 개인 네트워크 세션에 접근할 수 있는 컴퓨터에서 설정하세요.

## 컴퓨터에서 Codex 설정하기

- WorthTrail에서 에이전트 액세스를 열고 엔드포인트와 토큰을 복사해 Codex 프로세스가 읽을 수 있는 환경 변수 `WORTHTRAIL_MCP_TOKEN`에 저장합니다.
- Codex 사용자 설정(`~/.codex/config.toml`)에 아래 내용을 추가하세요. iPhone/iPad 연결 시에는 localhost 대신 기기에 표시된 주소를 입력합니다.
- 로컬 Codex 세션을 열고 `codex mcp list`를 확인한 뒤 기록 전 보유 종목과 통화를 먼저 조회하세요.

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"
````

## 펀드 환매 미리보기

“증권사 B 태그 펀드에서 50좌, 단가 1.20, 수수료 0.50 환매 미리보기를 만들어 줘”라고 요청하면 Codex가 해당 ID로 `record_sell`을 호출합니다. 거래일과 잔여 좌수를 확인하고 기록 권한이 켜진 상태에서 승인한 뒤 저장 결과를 검증하세요.

로컬 명세서 파일을 사용할 때는 해당 파일에만 접근 권한을 부여하고 모호한 행은 쓰기 전 초안으로 검토하세요. [Codex MCP 구성 가이드](https://developers.openai.com/codex/mcp/).

## 자주 묻는 질문

### Codex를 연결하면 증권사 주문 권한도 생기나요?

아니요. 조회 및 기록 권한 활성화 시 WorthTrail 장부 업데이트만 가능하며 증권사 거래 자격 증명은 보관하지 않습니다.

### 승인한 호출이 만료되었을 때는 어떻게 하나요?

현재 세션과 토큰을 확인하고 새 미리보기를 요청한 뒤 변경 없는 인자와 새 코드로 다시 전송하세요.

네이티브 일괄 거래는 Mac 1.4.64, iPhone/iPad LAN 세션은 1.4.65에서 추가되었습니다. 기준 버전: 1.4.69.

## 관련 가이드

- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [AI 어시스턴트로 주식과 펀드 거래 기록하기](https://worthtrail.app/ko/guides/ai-investment-tracker/)
- [과거 거래 명세서를 한 번의 승인 배치로 입력하기](https://worthtrail.app/ko/guides/bulk-investment-transactions/)
- [투자 거래 및 현금 내역](https://worthtrail.app/ko/mcp/tools/transactions/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
