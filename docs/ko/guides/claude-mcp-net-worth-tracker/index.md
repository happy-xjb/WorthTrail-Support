[HTML](https://worthtrail.app/ko/guides/claude-mcp-net-worth-tracker/)

# Claude Code로 포트폴리오를 조회하고 거래 기록하기

WorthTrail이 실행 중인 Mac이나 iPhone/iPad와 동일한 신뢰할 수 있는 Wi-Fi·개인용 핫스팟의 Windows PC/Mac에서 Claude Code를 연결할 수 있습니다. 먼저 “총자산과 부채가 얼마인가요?” 같은 조회로 시작한 뒤 필요할 때만 기록 권한을 켜세요.

## 터미널에서 연결하기

- Mac에서는 에이전트 액세스를 엽니다. iPhone/iPad에서는 세션을 시작하고 로컬 네트워크 권한을 허용한 뒤 신뢰할 수 있는 Wi-Fi에서 에이전트 액세스 화면을 열어 두세요.
- WorthTrail에 표시된 URL과 토큰으로 아래 명령을 실행해 사용자 범위 MCP 서버를 등록합니다(LAN 세션은 표시된 URL로 교체).
- Claude Code에서 `/mcp`를 열어 연결을 확인하고 쓰기 활성화 전에 `get_net_worth`와 `list_positions`를 먼저 호출합니다.

````
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp --header "Authorization: Bearer YOUR_TOKEN"
````

## 첫 조회에서 승인된 거래 기록까지

“취득 원가가 기록된 펀드는 어떤 것인가요?”를 확인한 뒤 ‘에이전트 변경 기록 허용’을 켜고 “이 펀드를 기준가 8.50으로 12좌 추가 매수하는 미리보기를 보여 줘”라고 요청합니다. 종목, 거래일, 가격, 현금 계좌를 확인하고 승인하면 Claude가 확인 코드와 함께 확정합니다.

## Claude Desktop과 원격 커넥터

위 터미널 명령은 Claude Code용입니다. Anthropic의 원격 커스텀 커넥터는 클라우드에서 접속하므로 기기 로컬 HTTP 엔드포인트에 직접 도달할 수 없습니다. 로컬 경로가 있는 클라이언트 런타임인지 확인하세요. [Claude Code MCP 문서](https://code.claude.com/docs/en/mcp) · [Anthropic 커넥터 요구 사항](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## 자주 묻는 질문

### 휴대폰에 주소가 뜨는데 Claude가 연결되지 않을 때는?

표시된 LAN 주소와 포트를 사용하고 에이전트 액세스 화면을 열어 둔 채 최신 토큰을 넣었는지 확인하세요. 컴퓨터에서 127.0.0.1는 해당 컴퓨터 자신을 가리킵니다.

네이티브 일괄 거래는 Mac 1.4.64, iPhone/iPad LAN 세션은 1.4.65에서 추가되었습니다. 기준 버전: 1.4.69.

## 관련 가이드

- [MCP로 포트폴리오 조회 및 투자 거래 기록](https://worthtrail.app/ko/mcp/)
- [과거 거래 명세서를 한 번의 승인 배치로 입력하기](https://worthtrail.app/ko/guides/bulk-investment-transactions/)
- [Codex로 주식과 펀드 거래 기록하기](https://worthtrail.app/ko/guides/codex-investment-tracking/)
- [투자 거래 및 현금 내역](https://worthtrail.app/ko/mcp/tools/transactions/)

[App Store에서 다운로드](https://apps.apple.com/kr/app/id6777620163)

업데이트 2026-12-12
