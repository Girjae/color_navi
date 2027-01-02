# Color Navi MCP Client & Test Suite

[한국어](#1-개요) | [English](#color-navi-mcp-client--test-suite-english)

---

## 1. 개요

`color_navi_mcp.exe`는 **Color Navi**의 OKLCH 색상 추천, 로고 BI 색상 추출, Common Control 상태 해석, 5종 코드 Export/Import, WCAG 2.1 대비 검사, 그리고 실행 중인 `color_navi_studio.exe` 실시간 동기화 기능을 **로컬 `stdio` MCP(Model Context Protocol)**로 제공하는 바이너리입니다.

- **네트워크 포트 개방 없음:** 표준 입출력(`stdin`/`stdout`) JSON-RPC 2.0과 현재 사용자 전용 Windows Named Pipe(`color_navi_studio_ipc_v1`)만 사용합니다.
- **제로 외부 의존성 Python 클라이언트:** `color_navi_mcp_client.py`와 `tests/test_color_navi_mcp.py`는 Python 3 표준 라이브러리만으로 동작합니다.

---

## 2. MCP 클라이언트 설정

릴리스 ZIP에서 `color_navi_mcp.exe`와 `color_navi_studio.exe`를 같은 폴더에 압축 해제한 뒤, 사용 중인 AI 코딩 도구(Antigravity, Claude Code, Cursor, VS Code 등)의 MCP 설정에 [mcp_client_config.example.json](mcp_client_config.example.json)을 참고해 등록하세요.

```json
{
  "mcpServers": {
    "color-navi": {
      "command": "C:/path/to/color_navi/color_navi_mcp.exe",
      "args": []
    }
  }
}
```

> `color_navi_studio.exe`를 켜 둔 상태에서 `sync_studio: true` 또는 `studio_apply_state`를 호출하면, AI가 생성·수정한 팔레트가 실행 중인 스튜디오 화면에 즉시 반영됩니다(Undo 지원).

---

## 3. 제공 도구 (9 Tools) & 리소스 (2 Resources)

| 종류 | 이름 | 설명 |
|---|---|---|
| Tool | `recommend_palette` | Primary/Accent HEX로부터 Light/Dark 16개 기본 색상과 대비율 추천 (`sync_studio` 지원) |
| Tool | `recommend_from_logo` | `.svg`/`.png` 로고에서 OKLab K-Means++로 Primary/Accent 추출 및 팔레트 추천 (`sync_studio` 지원) |
| Tool | `resolve_controls` | 3계층 명암 이동(`layer0`, `layer12`, `layer3`, `delta_l`) 및 추가 상태를 반영한 컨트롤 상태별 HEX 계산 |
| Tool | `export_tokens` | `css` / `ts` / `json` / `xaml` / `cpp` 5종 토큰 생성 및 원자적 파일 저장(`output_path`) |
| Tool | `import_tokens` | Export된 5종 코드(파일 또는 원문) 복원 및 보안 검증 (`sync_studio` 지원) |
| Tool | `check_contrast` | WCAG 2.1 명도 대비율 계산 및 목표 대비율(`min_ratio`)을 충족하는 OKLCH 명도 보정색 산출 |
| Tool | `studio_get_state` | 실행 중인 `color_navi_studio.exe`의 현재 색상·테마·계층·추가 상태 조회 |
| Tool | `studio_apply_state` | 실행 중인 `color_navi_studio.exe`에 색상·테마·스텝·추가 상태 실시간 반영 |
| Tool | `demo_image` | 격리 오프스크린 Studio를 자동 실행해 `hero.png`, `demo.gif`, `demo.mp4` 생성 및 기존 파일 `backup/` 백업 후 종료 |
| Resource | `color-navi://psychology-wheel` | 8개 색상 계열 × 3개 링(24개 한/영 심리 키워드 + OKLCH/HEX) |
| Resource | `color-navi://templates` | 등록된 Common Control 선언적 템플릿 및 표준 상태 목록 |

---

## 4. 테스트 실행 방법

```powershell
# 1) 기본 E2E 테스트 (color_navi_mcp.exe 경로 지정 또는 ../release/color_navi_mcp.exe 자동 탐색)
$env:COLOR_NAVI_MCP_EXE = "C:\path\to\color_navi_mcp.exe"
python -m unittest discover -s tests -v

# 2) 빠른 동작 스모크 체크
python color_navi_mcp_client.py "C:\path\to\color_navi_mcp.exe"

# 3) 실행 중인 color_navi_studio.exe와의 실시간 IPC 동기화까지 강제 검증
$env:COLOR_NAVI_TEST_LIVE_STUDIO = "1"
python -m unittest discover -s tests -v
```

---

# Color Navi MCP Client & Test Suite (English)

## 1. Overview

`color_navi_mcp.exe` exposes **Color Navi**'s OKLCH palette recommendation, logo BI extraction, Common Control state resolution, 5-format Export/Import, WCAG 2.1 contrast checking, and live `color_navi_studio.exe` synchronization over **local `stdio` MCP (Model Context Protocol)**.

- **Zero open network ports:** Communicates strictly via `stdin`/`stdout` JSON-RPC 2.0 and a current-user-only Windows Named Pipe (`color_navi_studio_ipc_v1`).
- **Zero-dependency Python suite:** Both `color_navi_mcp_client.py` and `tests/test_color_navi_mcp.py` use only the Python 3 standard library.

## 2. Quick Setup

Extract `color_navi_mcp.exe` and `color_navi_studio.exe` from the release ZIP, then add an entry modeled after [mcp_client_config.example.json](mcp_client_config.example.json) to your MCP host (Antigravity, Claude Code, Cursor, VS Code, etc.):

```json
{
  "mcpServers": {
    "color-navi": {
      "command": "C:/path/to/color_navi/color_navi_mcp.exe",
      "args": []
    }
  }
}
```

When `color_navi_studio.exe` is open, passing `"sync_studio": true` (or calling `studio_apply_state`) pushes changes directly into the live studio window with Undo support.

## 3. Running the E2E Tests

```powershell
$env:COLOR_NAVI_MCP_EXE = "C:\path\to\color_navi_mcp.exe"
python -m unittest discover -s tests -v

# Require live Named Pipe sync test with a running color_navi_studio.exe:
$env:COLOR_NAVI_TEST_LIVE_STUDIO = "1"
python -m unittest discover -s tests -v
```

