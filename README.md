# Color Navi (색나비)

> **"GUI 컨트롤 상태별 색상을 한 번에"**

[한국어](#배경) | [English](#color-navi-english) · [최신 다운로드](https://github.com/Girjae/color_navi/releases/latest) · [공식 제품 페이지](https://girjaesoft.com/product/color-navi/) · [Live Web 체험](https://wiki.girjaesoft.com/docs/design_system/color_navi/)

---

## 스크린 샷

![Color Navi 대표 화면](./hero.png)

![Color Navi 데모](./demo.gif)

---

## 배경

### 필요성
- **상태별 색상 설계의 반복과 주관성:** 하나의 GUI 컨트롤만 해도 `disabled`, `readonly`, `active`, `selected`, `coselected`, `recommended`, `warning`, `error`, `badge`, `hover`, `focused` 등 수많은 상태를 갖습니다. 이를 매번 수작업으로 고르면 화면마다 톤이 어긋나고 유지보수가 어려워집니다.
- **Light / Dark 테마와 가독성 깨짐:** 배경색이 바뀌거나 표면색을 약간만 조정해도 글자 대비율(WCAG)이 무너져 읽기 어려워지는 문제가 반복됩니다.
- **컨트롤 중첩 시 경계 소실:** ListView 위에 Button·TextBox가 올라가거나 ComboBox 드롭다운이 겹칠 때, 파생 토큰을 무분별하게 늘리지 않으면서도 계층 구분을 유지하기가 까다롭습니다.
- **멀티 플랫폼 토큰 동기화 비용:** WPF(XAML), C++(MFC/DirectX), 웹(CSS/TypeScript), JSON 스펙에 동일한 색상 체계를 수작업으로 옮겨 적는 과정에서 오타와 불일치가 발생합니다.

### 이름의 의미
**Color Navi(색나비)**는 하나의 이름에 두 가지 이미지를 겹쳐 지었습니다.
- **길잡이 (`Navigator`):** 비대칭으로 굽이치는 3차원 OKLCH 색공간에서 브랜드와 조화로운 색을 찾도록 도와주는 길잡이입니다.
- **나비 (`나비`, Korean: *navi*):** 날개를 활짝 펴고 색공간 위를 춤추듯 자유롭게 넘나드는 나비를 뜻합니다.

정사각형 단면 + 눈금 격자 + 내부 원의 단정한 기하학 구조를 유지하면서도, OKLCH 색공간을 자유롭게 이동해 원하는 색을 빠르게 찾을 수 있습니다.

---

## 주요기능

### 로고 기반 색상 추천 및 주요 색상 설정: 회사·장비 로고(`.svg`, `.png`)에서 `Primary`·`Accent` 자동 추출
#### 상세 설명
- `.svg` / `.png` 로고 파일을 선택하면 BI 핵심 색상(`Primary`, `Accent`)을 자동 추출하고, 이에 어울리는 `Light BG`와 `Dark BG`를 즉시 파생합니다.
- 8개 색상 계열 × 3개 동심원 링(24개 심리 키워드)의 **심리 색상환**과 채도 슬라이더가 포함된 **2D 색상 평면**(12색상 + 무채색 × 7명도) 팝업을 제공합니다.
- 주요 색상 4종 모두 `HEX`와 `R`, `G`, `B (0~255)` 직접 입력을 지원하며, `Primary`와 `Accent` 카드는 드래그 앤 드롭으로 맞바꿀 수 있습니다.

### OKLCH 16개 기본 색상과 3상태 의존성: 표면·글자·테두리 16색을 WCAG 대비와 함께 자동 추천
#### 상세 설명
- `Primary`, `Accent`, `Light BG`, `Dark BG`로부터 16개 기본 색상(`surface_*` 7종 + `font_*` 7종 + `border_*` 2종)을 기계적으로 산출합니다.
- 각 카드 중앙에 `Color Navi` 아이콘을, 우측에 `연동(Auto)` · `보정(Offset)` · `고정(Locked)` 3버튼을 배치했습니다. Surface를 조정하면 `연동` 상태인 짝 Font는 새 표면 명암에 맞춰 자동으로 고대비를 재계산합니다.

### Color Navi 공간 컨트롤 미세 조정: OKLCH 3차원 색공간을 직관적으로 탐색·조정
#### 상세 설명
- 정사각형 스테이지(`216×216`)에서 내부 원을 드래그해 수직 단면(`L × C`)을 이동하고 손을 떼면 중앙으로 탄성 복귀(Spring-back)하며, 테두리 회전 또는 마우스 휠로 궤도 링(`H`)을 조절합니다.
- 우측 수직 단면(`L × C`), 36분할 궤도 링(`H`), 하단 2D 전개 OKLCH 공간(`H 0°~360° × L`)에서도 직접 클릭·드래그로 미세 조정할 수 있으며, `color_navi` 프로젝트는 외부 NuGet 의존성 0개의 순수 .NET 9 / WPF 커스텀 컨트롤 라이브러리로 타 솔루션에서 그대로 재사용할 수 있습니다.

### 3계층 Common Control 스튜디오 & 선언적 확장: 중첩 컨트롤 경계 유지 및 커스텀 컨트롤·상태 추가
#### 상세 설명
- `_overlapped` 파생 토큰 없이 단일 색상을 유지하면서 `Layer 0 (Container)` · `Layer 1·2 (Interactive & Track)` · `Layer 3 (Overlay / ComboBox Dropbox)`의 명암 이동(`어둡게 / 유지 / 밝게`, `ΔL ∈ [0, 0.08]`)을 설정하고, `[1. 계층 명암 설정]` → `[2. 컨트롤별 상태 색상]` → `[3. 전체 컨트롤 프리뷰]`로 즉시 검증합니다.
- `built_in_templates.json`(11종 기본 컨트롤)과 `custom/*.json`으로 엔진 코드 수정 없이 신규 컨트롤을 추가할 수 있으며, Step 2 콤보박스에서 미지정 기본 상태를 고르거나 사용자 정의 상태(화이트리스트 검증)를 추가할 수 있습니다.

### 5종 코드 Export & Import 왕복: CSS · TypeScript · JSON · WPF XAML · C++ Header 즉시 생성 및 재편집
#### 상세 설명
- `CSS Variables (.css)`, `TypeScript (.ts)`, `JSON Tokens (.json)`, `WPF XAML (.xaml)`, `C++ Header (.h)` 5종 포맷을 원자적 저장(`File.Move`)으로 내보냅니다.
- 내보낸 5종 코드는 `Import...` 기능으로 언제든 다시 불러와 팔레트와 추가 상태를 복원하고 이어서 편집할 수 있습니다.

### 로컬 `stdio` MCP 서버 & Studio 실시간 동기화: AI 코딩 에이전트 연동과 실행 중인 스튜디오 즉시 반영
#### 상세 설명
- 외부 네트워크 포트를 열지 않고 `color_navi_mcp.exe`(`stdin`/`stdout` JSON-RPC 2.0)로 Antigravity, Claude Code, Cursor, VS Code 등의 AI 에이전트가 9개 도구(`recommend_palette`, `recommend_from_logo`, `resolve_controls`, `export_tokens`, `import_tokens`, `check_contrast`, `studio_get_state`, `studio_apply_state`, `demo_image`)와 2개 리소스(`color-navi://psychology-wheel`, `color-navi://templates`)를 직접 호출할 수 있습니다.
- 현재 사용자 전용 로컬 Windows Named Pipe(`color_navi_studio_ipc_v1`) 브리지를 통해 AI가 생성·수정한 팔레트를 실행 중인 `color_navi_studio.exe` 화면에 즉시 반영(Undo 지원)할 수 있으며, 설정 예시와 Python E2E 테스트는 [mcp_client/](mcp_client/README.md)에 공개되어 있습니다.

---

## 사용방법

1. [최신 릴리즈](https://github.com/Girjae/color_navi/releases/latest)에서 `color_navi_studio_<version>.zip`을 내려받아 원하는 폴더에 압축을 풉니다.
2. `color_navi_studio.exe`를 실행한 뒤 상단 주요 색상 영역에서 **`색상 추천...`**으로 `.svg`/`.png` 로고를 불러오거나, 심리 색상환·2D 색상 평면·HEX/RGB 입력으로 `Primary`와 `Accent`를 지정합니다.
3. 16개 기본 색상 카드에서 필요할 때만 `Color Navi` 아이콘으로 미세 조정하고 `연동 / 보정 / 고정` 상태를 선택합니다.
4. 하단 Common Control 프리뷰에서 `[1. 계층 명암 설정]` → `[2. 컨트롤별 상태 색상]` → `[3. 전체 컨트롤 프리뷰]` 순으로 확인한 뒤 원하는 포맷(`CSS`, `TS`, `JSON`, `WPF XAML`, `C++ Header`)으로 Export합니다.

<details>
<summary>Color Navi 컨트롤 단축키 및 MCP 서버 연동 설정 보기</summary>

#### Color Navi 컨트롤 조작 및 단축키
- **탐색 보폭 제어 (`>` 핸들):** 우측 핸들을 수평 드래그해 눈금 밀도를 4단계(`3×3` 미세 줌인 ~ `8×8` 광역 줌아웃)로 조절합니다. `Shift` 키를 누르면 `0.35×` 초정밀 배율이 적용됩니다.
- **키보드 단축키:** 방향키(`L`/`C`), `[`/`]` 또는 `-`/`+`(`H`), `Ctrl+Z`(Undo), `Esc`(닫기)
- **안전 리셋:** 좌하 `↺` 핸들 더블클릭 또는 0.5초 홀드로 `Auto` 상태로 복귀합니다.
- **실시간 언어 전환:** 상단 언어 토글로 한국어/영어를 즉시 전환합니다.

#### MCP 서버 연동 예시 (`color_navi_mcp.exe`)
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
자세한 도구 목록과 Python E2E 테스트 실행 방법은 [mcp_client/README.md](mcp_client/README.md)를 참고하세요.

</details>

---

## 핵심기술

- **순수 OKLab / OKLCH 수학 엔진:** 외부 색상 라이브러리 없이 Björn Ottosson의 OKLab/OKLCH 변환 공식, 지각 밝기(`L`)와 색상각(`H`)을 보존한 채 채도(`C`)만 24단계 이진 탐색으로 경계 안에 안착시키는 **sRGB Gamut Clamping**, 그리고 목표 대비율(`5.5:1`, `4.5:1`, `3.0:1`, `2.5:1`)을 충족할 때까지 `L`을 자동 보정하는 **WCAG 2.1 대비 엔진**을 순수 C#으로 구현했습니다.
- **로고 BI 색상 추출 파이프라인:** PNG와 SVG에서 OKLab K-Means++ 군집화와 점수화로 `Primary`/`Accent`를 선별하며, 단색 로고는 `+150°` 톤인톤 회전으로 `Accent`를 자동 합성합니다.
- **시맨틱 충돌 회피 & 3계층 엔진:** `Primary`의 `(H, C)`를 유지해 `Light BG (L=0.985)`와 `Dark BG (L=0.18)`를 파생하고, `Warning(78°)`·`Error(26°)`가 `Primary`와 `22°` 이내로 겹치면 자동 이격·경고합니다. 각 토큰은 `AUTO / OFFSET / LOCKED` 3상태로 계산되며 컨트롤 슬롯은 `Layer 0 / 1·2 / 3` 명암 이동(`ΔL`)을 반영합니다.
- **깜박임 없는 실시간 WPF 렌더링 최적화:** `WriteableBitmap`·픽셀 버퍼·36분할 궤도 링 `PathGeometry`·캔버스 도형을 영구 재사용하고 `144×40` 2D 맵 LUT를 1회 사전 계산하며, 프리뷰 브러시 제자리(In-place) 교체 + `DispatcherPriority.Render` 프레임 병합 + 120ms Export 디바운싱을 적용했습니다.

---

## 변경이력

> **SNS 자동 홍보 태그 (`snsie`)**  
> - 기본 정책: `Major` · `Minor` 버전 변경 시(`vX.Y.0`) 자동 홍보 캠페인 생성 / `Patch` · `Build` 변경 시(`vX.Y.Z`, `vX.Y.Z.B`) 자동 건너뜀  
> - `sns_skip`: 버전 이름과 같은 줄에 표기하면 Major/Minor 변경이어도 홍보를 건너뜁니다. (예: `### v1.2.0 sns_skip`)  
> - `sns_force`: 버전 이름과 같은 줄에 표기하면 Patch/Build 변경이어도 홍보 캠페인을 생성합니다. (예: `### v1.2.1 sns_force`)

### v1.1.2
#### Highlights
- MCP `demo_image` 도구 추가: 격리 오프스크린 `color_navi_studio.exe` + WPF `RenderTargetBitmap` + `Gyan.FFmpeg`로 `hero.png`, `demo.gif`, `demo.mp4`를 자동 생성하고 기존 파일을 `backup/`으로 안전하게 백업합니다.
- `README.md`에 `Color Navi` 컨트롤이 포함된 대표 스크린샷(`hero.png`)과 실시간 색상 변경 데모(`demo.gif`)를 추가했습니다.

#### Details
- `color_navi_studio`에 `--capture-mode`, `--pipe`, `--lang` CLI 옵션과 `capture_window` / `shutdown` IPC 액션, `Color Navi` 조종석 오프스크린 합성 렌더링 및 불투명 배경 채움 적용
- `color_navi` 하단 LCH 정보 텍스트에 `TextTrimming="CharacterEllipsis"` 적용으로 상태 문구 겹침 방지
- `-fps_mode vfr` + 2-pass `palettegen`/`paletteuse` 인코딩으로 `demo.gif` 경량화(`~1.0 MB`) 및 Python E2E 테스트 확장(`8 / 8`)

### v1.1.1
#### Highlights
- `README.md`를 길재소프트 제품 표준 구조(`PRODUCT_README_GUIDE.md`)에 맞춰 재정비하고 공식 제품 페이지 및 Live Web 체험 바로가기를 추가했습니다.

#### Details
- `snsie` 자동화 연동을 위한 2계층 `## 주요기능`, `## 사용방법`, `## 변경이력`(`sns_skip`/`sns_force` 규칙), `## 특이사항`, `## 공식채널` 섹션 적용
- Studio, MCP 서버(`color_navi_mcp`), Python 클라이언트의 패치 버전을 `1.1.1`로 동기화

### v1.1.0
#### Highlights
- 로컬 `stdio` MCP 서버(`color_navi_mcp.exe`) 추가 — 8개 도구와 2개 리소스로 AI 코딩 에이전트에서 Color Navi 기능 직접 호출
- 실행 중인 `color_navi_studio.exe`와 현재 사용자 전용 Windows Named Pipe(`color_navi_studio_ipc_v1`) 실시간 동기화 지원(Undo 지원)
- 외부 의존성 없는 공유용 Python MCP 클라이언트 및 E2E 테스트 스위트([mcp_client/](mcp_client/README.md)) 공개

#### Details
- 릴리스 ZIP에 `color_navi_studio.exe`와 `color_navi_mcp.exe` 동시 패키징 및 난독화 일괄 처리
- 난독화 환경에서 JSON/TypeScript Export 직렬화 호환성 개선(`Dictionary<string, object>` 전환)

<details>
<summary>이전 변경 이력 보기</summary>

### v1.0.0
- Color Navi Studio 최초 공개 (OKLCH 16개 기본 색상 추천, `.svg`/`.png` 로고 색상 추출, 심리 색상환 & 2D 색상 평면, `Color Navi` 공간 컨트롤, 3계층 Common Control 스튜디오, 5종 포맷 Export/Import 왕복, 한/영 실시간 전환)

</details>

---

## 라이선스

본 프로젝트는 **독점 무료 프리웨어(Proprietary — Freeware)**로 제공됩니다.

> **Copyright © 2026–2027 길재소프트 주식회사 (GIRJAESOFT Co., Ltd.). All rights reserved.**  
> https://girjaesoft.com/

1. **저작권 귀속:** 본 소프트웨어(`Color Navi`, `Color Navi Studio`, `Color Navi MCP Server`) 및 관련 바이너리에 대한 모든 저작권과 지식재산권은 **길재소프트 주식회사 (GIRJAESOFT Co., Ltd.)**에 귀속됩니다.
2. **무료 사용 및 제한 사항:** 개인 및 기업 사용자는 본 소프트웨어를 **무료로 사용**할 수 있습니다. 단, 저작권자의 사전 서면 허가 없이 무단 재배포, 재판매, 변조, 역공학(디컴파일·디스어셈블)하는 행위는 금지됩니다.
3. **Export 산출물의 자유로운 사용:** 본 소프트웨어의 Export 기능으로 생성된 색상 코드 및 토큰 파일(`CSS`, `TypeScript`, `JSON`, `WPF XAML`, `C++ Header`)은 상업·비상업 프로젝트에서 별도의 저작권 제한 없이 자유롭게 사용·수정·배포할 수 있습니다.

*본 소프트웨어는 "있는 그대로(AS IS)" 제공되며, 명시적 또는 묵시적인 어떠한 보증도 하지 않습니다.*

---

## 특이사항

- **지원 OS:** **Windows x64 (64-bit Windows)** 환경만 지원합니다.
- **실행 환경:** 자체 포함(Self-contained) 단일 실행 파일로 배포되므로 별도의 .NET 런타임 설치 없이 바로 실행할 수 있습니다.

---

## 공식채널

- **공식 홈페이지 & 기업/라이선스 문의**: https://girjaesoft.com/
- **공식 제품 페이지**: https://girjaesoft.com/product/color-navi/
- **기술 위키**: https://wiki.girjaesoft.com/
- **버그 제보 · 기능 제안**: https://github.com/Girjae/color_navi/issues
- **YouTube**: https://www.youtube.com/@girjaesoft
- **LinkedIn**: https://www.linkedin.com/company/girjaesoft/
- **X (Twitter)**: https://x.com/xGirjaesoft
- **Naver 블로그**: https://blog.naver.com/girjae

---

# Color Navi (English)

> **"All GUI control state colors, at once."**

[한국어](#color-navi-색나비) | [English](#background) · [Latest Release](https://github.com/Girjae/color_navi/releases/latest) · [Product Page](https://girjaesoft.com/product/color-navi/) · [Try Live Web](https://wiki.girjaesoft.com/docs/design_system/color_navi/)

---

## Screenshots

![Color Navi Hero](./hero.png)

![Color Navi Demo](./demo.gif)

---

## Background

### Why Color Navi?
- **Repetitive, subjective state color design:** A single GUI control can have many states (`disabled`, `readonly`, `active`, `selected`, `coselected`, `recommended`, `warning`, `error`, `badge`, `hover`, `focused`). Picking each color manually leads to inconsistent palettes and high maintenance cost.
- **Light / Dark theme & readability regressions:** Slightly shifting a background or surface color can easily break WCAG text contrast and make labels hard to read.
- **Loss of separation on overlapping controls:** When a Button or TextBox sits on top of a ListView—or a ComboBox dropdown opens over a container—preserving visual hierarchy without exploding derived tokens is difficult.
- **Multi-platform token synchronization:** Manually transcribing the same palette into WPF (XAML), C++ (MFC/DirectX), web (CSS/TypeScript), and JSON specifications is slow and error-prone.

### Meaning of the Name
**Color Navi** layers two complementary images into a single name:
- **`Navigator`:** A precise guide that helps you find brand-harmonious colors across the asymmetric 3D OKLCH color space.
- **`Navi` (나비, Korean for *butterfly*):** A butterfly spreading its wings and gliding freely across color space.

While keeping a clean geometric icon structure (**square cross-section + grid + inner circle**), the Color Navi control lets you move freely through OKLCH space to find the exact color you want quickly.

---

## Key Features

### Logo-Based Color Recommendation & Key Colors: Auto-extract `Primary` & `Accent` from `.svg` / `.png` logos
#### Details
- Extracts BI seed colors (`Primary`, `Accent`) from `.svg` or `.png` company/device logos and derives matching `Light BG` and `Dark BG` automatically.
- Includes an 8-family × 3-ring **Psychology Color Wheel** (24 emotional keywords) and a **2D Color Plane** (12 hues + neutral column × 7 lightness rows) with a live chroma intensity slider.
- Supports direct `HEX` and `R`, `G`, `B (0–255)` entry on all four key color cards, plus drag-and-drop swap between `Primary` and `Accent`.

### OKLCH 16 Base Colors & 3-State Dependency: Mechanically generate 16 base tokens with guaranteed WCAG contrast
#### Details
- Derives 16 base colors (7 `surface_*` + 7 `font_*` + 2 `border_*`) from `Primary`, `Accent`, `Light BG`, and `Dark BG`.
- Centers the `Color Navi` icon on each card with `Auto`, `Offset`, and `Locked` dependency controls side-by-side. Tuning a surface automatically re-links any paired `Auto` font for high WCAG contrast.

### Color Navi Spatial Control Fine-Tuning: Navigate and tune 3D OKLCH color space intuitively
#### Details
- Drag the inner circle inside the `216×216` square stage to shift across the vertical slice (`L × C`) with spring-back return on release, and rotate the rim or scroll the mouse wheel to turn the hue orbit (`H`).
- Directly click or drag on the vertical slice (`L × C`), 36-segment orbit ring (`H`), or 2D unfolded OKLCH plane (`H 0°–360° × L`). The standalone `color_navi` library has zero external NuGet dependencies (.NET 9 / WPF) and can be reused in other WPF solutions.

### 3-Layer Common Control Studio & Declarative Extensibility: Preserve nested contrast and add custom controls or states
#### Details
- Maintains a single color per control (no `_overlapped` token sprawl) using per-layer lightness shifts (`Darker / Keep / Lighter`, `ΔL ∈ [0, 0.08]`) across `Layer 0 (Container)`, `Layer 1·2 (Interactive & Track)`, and `Layer 3 (Overlay / ComboBox Dropbox)`, guided through `[1. Layer Contrast]` → `[2. Control States]` → `[3. All Controls]`.
- Register additional controls without modifying engine code via `built_in_templates.json` (11 built-in controls) or `custom/*.json`, and add unassigned factory or custom states (whitelist-validated) directly from Step 2.

### 5-Format Code Export & Import Roundtrip: Generate and restore CSS, TypeScript, JSON, WPF XAML, and C++ Headers
#### Details
- Exports `CSS Variables (.css)`, `TypeScript (.ts)`, `JSON Tokens (.json)`, `WPF XAML (.xaml)`, and `C++ Header (.h)` with atomic file replacement (`File.Move`).
- Re-import any of the 5 formats via `Import...` anytime to restore palette overrides and custom states and continue editing.

### Local `stdio` MCP Server & Live Studio Sync: Connect AI coding agents directly to Color Navi Studio
#### Details
- Without opening any network ports, `color_navi_mcp.exe` exposes 9 MCP tools (`recommend_palette`, `recommend_from_logo`, `resolve_controls`, `export_tokens`, `import_tokens`, `check_contrast`, `studio_get_state`, `studio_apply_state`, `demo_image`) and 2 resources (`color-navi://psychology-wheel`, `color-navi://templates`) over `stdin`/`stdout` JSON-RPC 2.0 for Antigravity, Claude Code, Cursor, VS Code, and other MCP hosts.
- Syncs palettes live into an open `color_navi_studio.exe` window (with Undo support) over a current-user-only local Windows Named Pipe (`color_navi_studio_ipc_v1`). See [mcp_client/](mcp_client/README.md) for host configuration examples and the zero-dependency Python E2E test suite.

---

## Usage

1. Download `color_navi_studio_<version>.zip` from the [Latest Release](https://github.com/Girjae/color_navi/releases/latest) and extract it to a folder.
2. Launch `color_navi_studio.exe` and click **`Recommend Colors...`** to pick an `.svg`/`.png` logo, or set `Primary` and `Accent` via the Psychology Color Wheel, 2D Color Plane, or direct HEX/RGB input.
3. Fine-tune any of the 16 base color cards with the `Color Navi` icon and choose `Auto`, `Offset`, or `Locked` dependency modes as needed.
4. Review `[1. Layer Contrast]` → `[2. Control States]` → `[3. All Controls]`, then export tokens in your target format (`CSS`, `TS`, `JSON`, `WPF XAML`, or `C++ Header`).

<details>
<summary>Color Navi Controls, Shortcuts & MCP Host Configuration</summary>

#### Color Navi Controls & Shortcuts
- **Step Density Handle (`>`):** Drag horizontally to select 4 grid densities (`3×3` zoomed-in fine step to `8×8` wide step). Hold `Shift` for `0.35×` precision mode.
- **Keyboard Shortcuts:** Arrow keys (`L`/`C`), `[`/`]` or `-`/`+` (`H`), `Ctrl+Z` (Undo), `Esc` (Close).
- **Safe Reset:** Double-click or hold the bottom-left `↺` handle for 0.5s to reset to `Auto`.
- **Live Bilingual UI:** Toggle Korean / English live from the top bar.

#### Example MCP Host Config (`color_navi_mcp.exe`)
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
See [mcp_client/README.md](mcp_client/README.md) for full tool documentation and Python E2E test commands.

</details>

---

## Core Technologies

- **Pure OKLab / OKLCH Math Engine (`color_navi/oklch_math.cs`):** Pure C# implementation of Björn Ottosson's OKLab/OKLCH conversion formulas, 24-step binary-search **sRGB Gamut Clamping** preserving `L` and `H`, and a **WCAG 2.1 contrast engine** that adjusts `L` to hit target ratios (`5.5:1`, `4.5:1`, `3.0:1`, `2.5:1`).
- **Logo BI Color Extraction Pipeline (`logo_color_extractor.cs`):** Extracts candidates from PNG and SVG, then runs OKLab K-Means++ clustering and scoring to choose `Primary` and `Accent` (synthesizing a `+150°` tone-in-tone `Accent` for monochrome logos).
- **Semantic Separation & 3-Layer Engine (`color_recommender.cs`, `control_catalog.cs`):** Derives `Light BG (L=0.985)` and `Dark BG (L=0.18)` from Primary's `(H, C)`, automatically separates `Warning (78°)` and `Error (26°)` when within `22°` of `Primary`, and resolves `AUTO / OFFSET / LOCKED` tokens plus `Layer 0 / 1·2 / 3` lightness shifts.
- **Flicker-Free Real-Time WPF Rendering:** Reuses `WriteableBitmap`, pixel buffers, 36 orbit-ring `PathGeometry` segments, and canvas shapes across frames; precomputes the `144×40` 2D map LUT once; updates preview brushes in-place; coalesces live drags to `DispatcherPriority.Render`; and debounces large code exports (120ms).
- **Defense-in-Depth Security & Portless Local IPC:** Pure data parsing (no `XamlReader`), XML DTD/XXE prohibition (`DtdProcessing.Prohibit`, `XmlResolver = null`), file size caps (2 MB code / 10 MB logo), JSON depth cap (`MaxDepth = 16`), `500ms` regex timeout, strict state identifier whitelisting (`^[a-z][a-z0-9_]{1,23}$`), and current-user-only local Named Pipe IPC (`PipeOptions.CurrentUserOnly`).

---

## Release Notes

> **SNS Auto-Promotion Tags (`snsie`)**  
> - Default policy: `Major` / `Minor` version bumps (`vX.Y.0`) automatically generate an SNS promotion campaign; `Patch` / `Build` bumps (`vX.Y.Z`, `vX.Y.Z.B`) are skipped automatically.  
> - `sns_skip`: Place on the same line as the version heading to skip promotion even on a Major/Minor release (e.g., `### v1.2.0 sns_skip`).  
> - `sns_force`: Place on the same line as the version heading to trigger promotion even on a Patch/Build release (e.g., `### v1.2.1 sns_force`).

### v1.1.2
#### Highlights
- Added MCP `demo_image` tool: launches an isolated off-screen `color_navi_studio.exe` instance to render `hero.png`, `demo.gif`, and `demo.mp4` via WPF `RenderTargetBitmap` + `Gyan.FFmpeg` with automatic `backup/` rotation.
- Added the `Color Navi` hero screenshot (`hero.png`) and live color-tuning demo (`demo.gif`) to `README.md`.

#### Details
- Added `--capture-mode`, `--pipe`, and `--lang` startup flags plus `capture_window` / `shutdown` IPC actions, off-screen `Color Navi` cockpit compositing, and opaque window background fill
- Applied `TextTrimming="CharacterEllipsis"` on the `Color Navi` bottom LCH readout to prevent overlap with status messages
- Optimized `demo.gif` encoding with `-fps_mode vfr` + 2-pass `palettegen`/`paletteuse` (`~1.0 MB`) and expanded Python E2E coverage (`8 / 8`)

### v1.1.1
#### Highlights
- Standardized `README.md` to the GIRJAESOFT product documentation structure (`PRODUCT_README_GUIDE.md`) and added Official Product Page and Live Web links.

#### Details
- Applied two-tier `## Key Features`, `## How to Use`, `## Changelog` (`sns_skip`/`sns_force` policy), `## Notes`, and `## Official Channels` sections for `snsie` automation
- Synced patch version to `1.1.1` across Studio, MCP server (`color_navi_mcp`), and Python client

### v1.1.0
#### Highlights
- Added local `stdio` MCP server (`color_navi_mcp.exe`) exposing 8 tools and 2 resources to AI coding agents with zero open network ports
- Added live `color_navi_studio.exe` synchronization over a current-user-only Windows Named Pipe (`color_navi_studio_ipc_v1`) with Undo support
- Published the zero-dependency Python MCP client and E2E test suite ([mcp_client/](mcp_client/README.md))

#### Details
- Bundled both `color_navi_studio.exe` and `color_navi_mcp.exe` in a single obfuscated release ZIP
- Improved JSON/TypeScript export serialization compatibility under obfuscation (`Dictionary<string, object>`)

<details>
<summary>Previous Releases</summary>

### v1.0.0
- Initial public release of Color Navi Studio (OKLCH 16 base color recommendation, `.svg`/`.png` logo extraction, Psychology Color Wheel & 2D Color Plane, `Color Navi` spatial control, 3-layer Common Control Studio, 5-format Export/Import roundtrip, live KR/EN switching)

</details>

---

## License

This software is provided as **Proprietary Freeware**.

> **Copyright © 2026–2027 GIRJAESOFT Co., Ltd. (길재소프트 주식회사). All rights reserved.**  
> https://girjaesoft.com/

1. **Ownership:** All copyrights and intellectual property rights in this software (`Color Navi`, `Color Navi Studio`, `Color Navi MCP Server`) and its distributed binaries remain the exclusive property of **GIRJAESOFT Co., Ltd.**
2. **Freeware Use & Restrictions:** Both individuals and organizations may use this software **free of charge**. Unauthorized redistribution, resale, modification, or reverse engineering (including decompilation or disassembly) without prior written permission from GIRJAESOFT Co., Ltd. is prohibited.
3. **Unrestricted Use of Exported Output:** Color code and token files generated via the Export feature (`CSS`, `TypeScript`, `JSON`, `WPF XAML`, `C++ Header`) may be freely used, modified, and distributed in both commercial and non-commercial projects without restriction.

*This software is provided "AS IS", without warranty of any kind, express or implied.*

---

## Notes

- **Supported OS:** **Windows x64 (64-bit Windows)** only.
- **Runtime:** Distributed as self-contained single-file executables—no separate .NET runtime installation is required.

---

## Official Channels

- **Official Website & Enterprise/Licensing Inquiries**: https://girjaesoft.com/
- **Official Product Page**: https://girjaesoft.com/product/color-navi/
- **Technical Wiki**: https://wiki.girjaesoft.com/
- **Bug Reports & Feature Requests**: https://github.com/Girjae/color_navi/issues
- **YouTube**: https://www.youtube.com/@girjaesoft
- **LinkedIn**: https://www.linkedin.com/company/girjaesoft/
- **X (Twitter)**: https://x.com/xGirjaesoft
- **Naver Blog**: https://blog.naver.com/girjae
