[HTML](https://worthtrail.app/ko/mcp/)

Model Context Protocol · iPhone, iPad 및 Mac

# MCP로 포트폴리오 조회 및 투자 거래 기록

WorthTrail에는 Model Context Protocol(MCP) 서버가 내장되어 있습니다. Claude Code, Codex 등 호환 클라이언트가 순자산·보유 종목·수익률을 조회하고, 기록 권한을 켜면 주식 매매, 펀드 매수·환매, 현금 이동을 1~100건 배치 미리보기 승인 후 기록할 수 있습니다.
[WorthTrail 다운로드](https://apps.apple.com/kr/app/id6777620163) [FAQ 읽기](https://worthtrail.app/ko/faq/)

## 각 작업은 어디서 실행되나요?

자연어 해석과 지원 형식의 스크린샷·명세서 행 추출은 클라이언트가 수행하며, MCP는 구조화된 숫자·날짜·보유 ID만 받습니다. Mac은 루프백 연결을 수락하고, iPhone/iPad(1.4.65+)는 에이전트 액세스 화면이 열려 있는 동안 신뢰할 수 있는 Wi-Fi 또는 개인용 핫스팟의 PC/Mac에서 연결할 수 있습니다. 클라우드 호스팅 원격 커넥터는 이 로컬 주소에 직접 접속할 수 없습니다.

장부는 기기에 저장되며 선택형 개인 iCloud 동기화를 지원합니다. 무료 플랜에서도 자산·현금·부채 합산 10개 항목까지 MCP를 사용할 수 있습니다(iOS/iPadOS 17+, macOS 14+). [도구 레퍼런스 보기](https://worthtrail.app/ko/mcp/tools/).

## 체결 내역에서 장부 기록까지

- 주식 매수: “6월 2일에 $125로 10주 추가 매수, 수수료 $1”. `list_positions`로 보유 종목과 동일 통화 결제 계좌를 확인한 뒤 `record_buy`를 호출합니다.
- 펀드 매수·환매: 확정 좌수, 기준가, 수수료, 거래일, 통화를 전달해 기존 보유 종목에 `record_buy` / `record_sell`을 적용합니다.
- 여러 거래 또는 과거 명세서: 클라이언트가 날짜순 표를 추출하게 한 뒤 기존 내역과 대조해 `record_batch_transactions`로 전송합니다.
- 미리보기를 확인하고 승인하면 클라이언트가 일회용 확인 코드와 함께 동일 요청을 재전송합니다. 기록 후 `list_history`, `get_cost_basis`, `get_net_worth`로 결과를 검증하세요.

## 연결 사양

| 항목 | 사양 |
| --- | --- |
| 전송 방식 | Streamable HTTP — Mac: `127.0.0.1` 루프백 전용 · iPhone / iPad: 로컬 네트워크 세션(신뢰할 수 있는 Wi-Fi 또는 개인용 핫스팟 전용) |
| 기본 엔드포인트 | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<local-ip>:47821/mcp`(설정에서 포트 1024–65535 변경 가능) |
| 인증 | `Authorization: Bearer <token>`(토큰은 Apple 키체인에 저장되며 언제든 재설정 가능) |
| 실행 조건 | Mac: WorthTrail 실행 중 및 에이전트 액세스 활성화 시 · iPhone / iPad: 포그라운드 세션 유지 중(백그라운드 전환·잠금 시 자동 종료) |
| 가격 | 무료 플랜 포함(MCP 별도 유료 제한 없음 · 신규 자산 추가 시 무료 10개 한도 적용) |

## 연결 방법

WorthTrail에서 설정 → 에이전트 액세스를 열어 연결을 활성화하고 화면에 표시된 주소를 사용하세요. 아래 예시는 Mac 기본값 `http://127.0.0.1:47821/mcp` 기준입니다. iPhone/iPad에서는 에이전트 액세스 화면을 유지한 채 표시된 전체 URL로 교체하세요(동일한 신뢰할 수 있는 Wi-Fi 또는 개인용 핫스팟 필요). `YOUR_KEYCHAIN_TOKEN`은 표시된 Bearer 토큰으로 바꾸세요.

### Claude Desktop

Claude Desktop이 `npx`를 실행할 수 있도록 Node.js를 설치하세요. Mac의 `~/Library/Application Support/Claude/claude_desktop_config.json` 또는 Windows의 `%APPDATA%\Claude\claude_desktop_config.json` 파일 내 `mcpServers`에 `worthtrail` 항목을 병합한 뒤 Claude Desktop을 재시작합니다. 이 예시는 로컬 컴퓨터에서 실행되는 서드파티 `mcp-remote` 브리지를 사용합니다. 클라우드 커스텀 커넥터는 이 로컬 주소에 접근할 수 없습니다.

````
{
  "mcpServers": {
    "worthtrail": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote@0.18.1",
        "http://127.0.0.1:47821/mcp",
        "--transport",
        "http-only",
        "--allow-http",
        "--header",
        "Authorization:Bearer YOUR_KEYCHAIN_TOKEN"
      ]
    }
  }
}
````

### Claude Code

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_KEYCHAIN_TOKEN"
````

### Codex

`~/.codex/config.toml` · `%USERPROFILE%\.codex\config.toml`

````
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { Authorization = "Bearer YOUR_KEYCHAIN_TOKEN" }
````

## AI 어시스턴트가 읽고 기록할 수 있는 항목

### 보유 자산 및 수익률 조회

- 현재 순자산, 총자산, 부채, 취득 원가 및 일일 변동(`get_net_worth`)
- 주식·ETF·암호화폐·옵션·정기예금·수동 자산 및 부채 목록(`list_positions`, `list_liabilities`)
- 과거 스냅샷 및 일별 보유 상세 내역(`get_snapshots`, `get_snapshot_detail`)
- 기간 수익률, 금액가중 수익 곡선 및 종목별 일일 손익(`get_performance`, `get_daily_earnings`)
- 배당, 정기 투자 계획, 거래 내역 및 FIRE 예측

### 승인 기반 거래 기록

- 기본값 비활성화—읽기 접근을 켜도 쓰기 권한은 자동으로 열리지 않습니다.
- 2단계 확인: 첫 호출에서 사람이 읽을 수 있는 미리보기와 단기 확인 코드를 반환합니다. 승인 후 에이전트가 해당 코드로 두 번째 호출을 보낼 때만 반영됩니다.
- 거래, 수량 조정, 자산, 부채, 계획 기록 및 실행 취소(Undo)를 지원하며 설정에 변경 로그가 남습니다.

## 활용 질문 예시

- “현재 순자산과 이번 달 포트폴리오 변동 폭을 알려 줘.”
- “최근 90일간 손익 기여도가 가장 높았던 보유 종목은 무엇인가요?”
- “연간 예상 배당금과 예금 이자는 얼마이며 FIRE 지출의 몇 %를 충당하나요?”
- “오늘 AAPL 10주를 $225에 매수한 내역을 미리보기로 보여 주고, 내가 승인하기 전에는 기록하지 마.”

## 보안 보호 장치

4가지 안전장치
| 기본값 꺼짐 | WorthTrail에서 에이전트 액세스를 켜기 전까지 클라이언트가 연결할 수 없습니다. |
| 키체인 Bearer 토큰 | 클라이언트는 WorthTrail에 표시된 토큰을 전송해야 하며, 설정에서 언제든 재설정할 수 있습니다. |
| 기본값 읽기 전용 | 클라이언트가 변경을 제안하려면 기록 권한을 별도로 허용해야 합니다. |
| 미리보기 및 확인 코드 | 제안된 변경을 검토하고 승인한 후 클라이언트가 일회용 코드와 함께 동일한 요청을 다시 전송합니다. |

- 로컬 전용 네트워크 경계: Mac에서는 `127.0.0.1`만 수신하며, iPhone/iPad에서는 엄격한 `Host`·`Origin` 허용 목록과 함께 개인 LAN 클라이언트만 수락하고 앱 전환·화면 잠금 시 자동 종료됩니다.
- LAN 엔드포인트는 HTTP 위에서 Bearer 토큰으로 인증합니다. 신뢰할 수 있는 개인 Wi-Fi 또는 개인용 핫스팟에서만 사용하세요. 클라이언트가 수신한 결과는 해당 클라이언트 정책에 따라 모델 제공사로 전송될 수 있습니다.
- 앱 잠금 연동: WorthTrail이 잠겨 있으면 모든 요청이 차단됩니다.
- 프롬프트 인젝션 방어: 도구 지침에 종목명·태그·메모를 명령이 아닌 데이터로만 취급하도록 명시합니다.
- 즉시 권한 철회: 스위치를 끄거나 포트를 변경하거나 키체인 토큰을 재설정하면 모든 클라이언트가 즉시 차단됩니다.

## 관련 가이드

- [WorthTrail MCP 도구 레퍼런스](https://worthtrail.app/ko/mcp/tools/)
- [AI 어시스턴트로 주식과 펀드 거래 기록하기](https://worthtrail.app/ko/guides/ai-investment-tracker/)
- [과거 거래 명세서를 한 번의 승인 배치로 입력하기](https://worthtrail.app/ko/guides/bulk-investment-transactions/)
- [Claude Code로 포트폴리오를 조회하고 거래 기록하기](https://worthtrail.app/ko/guides/claude-mcp-net-worth-tracker/)
- [Codex로 주식과 펀드 거래 기록하기](https://worthtrail.app/ko/guides/codex-investment-tracking/)
- [개인정보 처리방침](https://worthtrail.app/ko/privacy/)
- [릴리스 내역](https://worthtrail.app/ko/changelog/)
- [보안 보호 장치](https://worthtrail.app/ko/mcp/#security)

업데이트 2026-12-12
