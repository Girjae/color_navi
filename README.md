# Color Navi (색나비)

[한국어](#1-배경) | [English](#color-navi-english)

---

## 1. 배경

### 슬로건
> **"GUI 컨트롤 상태별 색상을 한 번에"**

### 이름의 의미: `Navigator` + `나비`
**Color Navi(색나비)**는 하나의 이름에 두 가지 이미지를 겹쳐 지었습니다.

- **길잡이 (`Navigator`):** 비대칭으로 굽이치는 3차원 OKLCH 색공간에서 브랜드와 조화로운 색을 찾도록 도와주는 길잡이입니다.
- **나비 (`나비`, Korean: *navi*):** 날개를 활짝 펴고 색공간 위를 춤추듯 자유롭게 넘나드는 나비를 뜻합니다.

실제 Color Navi 아이콘은 **정사각형 단면 + 눈금 격자 + 내부 원**의 단정한 기하학 구조를 유지하면서도, OKLCH 색공간을 자유롭게 이동해 원하는 색을 빠르게 찾는 데 도움을 줍니다.

---

## 2. 필요성

데스크톱·임베디드·웹 소프트웨어를 새로 개발하거나 브랜드·장비 라인업이 바뀔 때마다 개발팀은 항상 같은 문제에 부딪힙니다.

- **상태별 색상 설계의 반복과 주관성:** 하나의 GUI 컨트롤만 해도 `disabled`, `readonly`, `active`, `selected`, `coselected`, `recommended`, `warning`, `error`, `badge`, `hover`, `focused` 등 수많은 상태를 갖습니다. 이를 매번 수작업으로 고르면 화면마다 톤이 어긋나고 유지보수가 어려워집니다.
- **Light / Dark 테마와 가독성 깨짐:** 배경색이 바뀌거나 표면색을 약간만 조정해도 글자 대비율(WCAG)이 무너져 읽기 어려워지는 문제가 반복됩니다.
- **컨트롤 중첩 시 경계 소실:** ListView 위에 Button·TextBox가 올라가거나 ComboBox 드롭다운이 겹칠 때, 파생 토큰을 무분별하게 늘리지 않으면서도 계층 구분을 유지하기가 까다롭습니다.
- **멀티 플랫폼 토큰 동기화 비용:** WPF(XAML), C++(MFC/DirectX), 웹(CSS/TypeScript), JSON 스펙에 동일한 색상 체계를 수작업으로 옮겨 적는 과정에서 오타와 불일치가 발생합니다.

---

## 3. 솔루션

**Color Navi**는 **회사 로고 또는 장비 로고(`.svg`, `.png`)에서 `Primary` 색상과 `Accent` 색상을 추출**하고, 인간 지각에 균일한 **OKLCH 색공간**을 기반으로 **16개 기본 색상과 GUI Common Control 상태별 색상을 기계적으로 추천**합니다.

1. **로고 / 감성에서 즉시 출발:** `.svg`·`.png` 로고 파일에서 BI 핵심 색상을 자동 추출하거나, 심리 색상환·2D 색상 평면·HEX/RGB 직접 입력으로 주요 색상을 지정합니다.
2. **기계적 추천과 대비 보장:** `Primary`, `Accent`, `Light BG`, `Dark BG`로부터 16개 기본 색상(`surface_*` 7종 + `font_*` 7종 + `border_*` 2종)과 11종 Common Control 상태별 색상을 자동 산출합니다.
3. **직관적 미세 조정:** 추천 결과를 그대로 쓰거나, `Color Navi` 컨트롤로 OKLCH 공간에서 미세 조정하고 `연동(Auto)` · `보정(Offset)` · `고정(Locked)` 의존성으로 취향을 보존합니다.
4. **코드 Export & Import 왕복:** 완성된 팔레트를 CSS / TypeScript / JSON / WPF XAML / C++ Header 5종으로 내보내고, 언제든 다시 불러와(Import) 이어서 편집할 수 있습니다.

---

## 4. 기능 (특징)

### 주요 색상 설정 및 로고 추천
- **로고 기반 색상 추천 (`색상 추천...`):** `.svg` / `.png` 로고 파일에서 Primary·Accent 색상을 자동 추출하고 Light/Dark 배경을 파생합니다.
- **심리 색상환 & 2D 색상 평면 팝업:** 8개 색상 계열 × 3개 동심원 링(24개 심리 키워드)의 심리 색상환과 채도 슬라이더가 포함된 2D 색상 평면(12색상 + 무채색 × 7명도)을 제공합니다. Light/Dark BG 선택기에는 Primary `H·C`를 유지한 4단계 빠른 추천 바도 포함됩니다.
- **HEX / RGB 직접 입력 & P/A 스왑:** 주요 색상 4종 모두 `HEX`와 `R`, `G`, `B (0~255)`를 직접 입력할 수 있으며, `Primary`와 `Accent` 카드는 드래그 앤 드롭으로 맞바꿀 수 있습니다.

### 16개 기본 색상 & 3계층 Common Control 스튜디오
- **16개 기본 색상 + 3상태 의존성:** 카드 중앙에 `Color Navi` 아이콘을, 우측에 `연동(Auto)` · `보정(Offset)` · `고정(Locked)` 3버튼을 배치했습니다. Surface를 조정하면 `연동` 상태인 짝 Font는 새 표면 명암에 맞춰 자동으로 고대비를 재계산합니다.
- **3계층 명암 보정 & 3단계 스텝 UX:** `_overlapped` 파생 토큰 없이 단일 색상을 유지하면서 `Layer 0 (Container)` · `Layer 1·2 (Interactive & Track)` · `Layer 3 (Overlay / ComboBox Dropbox)`의 명암 이동(`어둡게 / 유지 / 밝게`, `ΔL ∈ [0, 0.08]`)을 설정하고, `[1. 계층 명암 설정]` → `[2. 컨트롤별 상태 색상]` → `[3. 전체 컨트롤 프리뷰]`로 검증합니다.
- **선언적 컨트롤 확장 & 상태 추가:** `built_in_templates.json`(11종 기본 컨트롤)과 `custom/*.json`으로 엔진 수정 없이 신규 컨트롤을 추가할 수 있습니다. Step 2의 입력 가능한 콤보박스에서 미지정 기본 상태를 선택하거나 사용자 정의 상태(보안 화이트리스트 검증)를 추가할 수 있습니다.

### Export / Import · MCP 서버 · 보안 · 재사용성
- **5종 포맷 Export & Import 왕복:** `CSS Variables (.css)`, `TypeScript (.ts)`, `JSON Tokens (.json)`, `WPF XAML (.xaml)`, `C++ Header (.h)` 5종을 원자적 저장(`File.Move`)으로 내보내고 `Import...`로 다시 복원합니다.
- **로컬 `stdio` MCP 서버 & Studio 실시간 동기화 (`color_navi_mcp.exe`):** 외부 포트 개방 없이 JSON-RPC 2.0(`stdin`/`stdout`)과 로컬 Windows Named Pipe(`color_navi_studio_ipc_v1`)로 AI 에이전트(Antigravity, Claude Code, Cursor 등)가 색상 추천·로고 추출·컨트롤 해석·Export/Import·WCAG 대비 검사를 호출하고, 실행 중인 `color_navi_studio.exe` 화면에 즉시 반영할 수 있습니다. 설정 예시와 Python E2E 테스트는 [mcp_client/](mcp_client/README.md)를 참고하세요.
- **심층 방어(Defense-in-Depth):** 코드 실행 없는 순수 데이터 파싱(`XamlReader` 미사용), XML DTD/XXE 차단(`DtdProcessing.Prohibit`, `XmlResolver = null`), 파일 크기 상한(코드 2 MB / 로고 10 MB), JSON 깊이 제한(`MaxDepth = 16`), 정규식 타임아웃(`500ms`), 상태명 화이트리스트(`^[a-z][a-z0-9_]{1,23}$`, `__` 및 예약어 차단)를 적용했습니다.
- **독립 재사용 라이브러리 & 다국어:** `color_navi` 프로젝트는 외부 NuGet 의존성 0개의 순수 .NET 9 / WPF 커스텀 컨트롤 라이브러리로 타 WPF 솔루션에서 그대로 참조 가능하며, 스튜디오는 실시간 한글/영어 전환을 지원합니다.

---

## 5. 핵심 기술

### A. OKLCH 색공간에서 색상을 추천하는 기술

1. **순수 OKLab / OKLCH 수학 엔진 (`color_navi/oklch_math.cs`)**
   - 외부 색상 라이브러리 없이 Björn Ottosson의 OKLab/OKLCH 변환 공식을 순수 C#으로 구현했습니다.
   - sRGB 색역을 벗어난 OKLCH 색상은 지각 밝기(`L`)와 색상각(`H`)을 보존한 채 채도(`C`)만 24단계 이진 탐색으로 경계 안쪽에 안착시키는 **sRGB Gamut Clamping**을 수행합니다.
   - **WCAG 2.1 상대 휘도 및 명도 대비율(1~21)** 계산과 목표 대비율(`5.5:1`, `4.5:1`, `3.0:1`, `2.5:1`)에 도달할 때까지 `L`을 자동 보정하는 엔진을 내장했습니다.

2. **로고 BI 색상 추출 파이프라인 (`color_navi_studio/control_template/logo_color_extractor.cs`)**
   - **PNG:** 최대 `128×128` 다운샘플링 → 알파(`< 0.85`) 노이즈 제거 → 외곽 테두리 OKLab 거리(`≤ 0.045`) BFS 배경 마스킹 → 유채(`C ≥ 0.035`, `L ∈ [0.08, 0.94]`) 분리.
   - **SVG:** DTD 금지 XML/CSS 파서로 `<style>` 규칙·인라인 스타일·요소 속성(`fill`, `stroke`, `stop-color`)의 색상을 도형 크기 기반 가중치로 수집.
   - **OKLab K-Means++ 군집화 & 점수화:** 최대 6개 군집(10회 반복) → `ΔE_OK ≤ 0.05` 병합 → 면적·채도·적정 명도 점수($\sqrt{\text{areaRatio}} \times f_{\text{Chroma}} \times f_{\text{Lightness}}$)로 `Primary`를 선정하고, `C ≥ 0.05`·색상각 거리 `≥ 38°` 후보를 `Accent`로 선택합니다(단색 로고는 `+150°` 톤인톤 회전으로 `Accent` 자동 합성).

3. **16색 팔레트 · 3상태 의존성 · 3계층 보정 엔진 (`color_recommender.cs`, `control_catalog.cs`)**
   - `Primary`의 `(H, C)`를 유지한 채 명도만 이동해 `Light BG (L=0.985)`와 `Dark BG (L=0.18)`를 파생합니다.
   - `Warning(78°)`·`Error(26°)` 색조가 `Primary`와 `22°` 이내로 겹치면 자동으로 이격하고 경고를 표시하며, `Recommended`는 `Primary`와 `Accent`의 중간 Hue에서 시맨틱 충돌을 회피해 산출합니다.
   - 각 토큰은 `AUTO`(완전 연동), `OFFSET`(`ΔL, ΔC, ΔH` 상대 보정 유지), `LOCKED`(절대색 고정)의 3상태로 계산되며, 컨트롤 슬롯은 `Layer 0 / 1·2 / 3` 명암 이동(`ΔL`)을 반영해 최종 색상을 결정합니다.

### B. `Color Navi` 컨트롤로 OKLCH 색공간에서 색상을 미세 조정하는 기술

1. **공간 좌표계와 조종석(Cockpit) 조작 (`color_navi/color_navi.cs`, `color_navi.xaml`)**
   - **정사각형 스테이지 (`216×216`):** 내부 원을 드래그하면 수직 단면(`L × C`)을 이동하고 손을 떼면 중앙으로 **탄성 복귀(Spring-back)**합니다. 내부 원 테두리를 회전하거나 마우스 휠을 굴리면 궤도 링(`H`)이 회전합니다.
   - **탐색 보폭 제어 (`>` 핸들):** 우측 컨트롤 포인트를 수평 드래그해 눈금 밀도를 4단계(`3×3` 미세 줌인 ~ `8×8` 광역 줌아웃)로 조절합니다. `Shift` 키를 누르면 `0.35×` 초정밀 배율이 적용됩니다.
   - **연동 시각화 계기판:** 우측의 **수직 단면(`L × C`)**과 **36분할 궤도 링(`H`)**, 하단의 **2D 전개 OKLCH 공간(`H 0°~360° × L`)** 모두 직접 클릭·드래그로 색상을 조작할 수 있습니다.
   - **안전 리셋 & 키보드 단축키:** 좌하 `↺` 핸들 더블클릭 또는 0.5초 홀드로 Auto 리셋을 지원하며, 방향키(`L`/`C`), `[`/`]`·`-`/`+`(`H`), `Ctrl+Z`(Undo), `Esc`(닫기)로 키보드 미세 조정이 가능합니다.

2. **깜박임 없는 실시간 WPF 렌더링 최적화**
   - `WriteableBitmap`과 픽셀 버퍼를 재사용하고, 2D 전개 맵(`144×40`)의 최대 채도 및 삼각함수 테이블(LUT)을 최초 1회만 사전 계산해 색역 탐색 비용을 제거했습니다.
   - 궤도 링 36개 아크 `PathGeometry`와 스테이지·단면·2D 맵·Idle 캔버스의 모든 도형 인스턴스를 영구 재사용(`Children.Clear()` 제거)하고, 프리뷰 영역은 시각 트리를 파괴하지 않고 변경된 브러시만 제자리(In-place)에서 교체합니다.
   - 연속 드래그 입력은 `DispatcherPriority.Render` 프레임 단위로 병합하고 대용량 Export 코드 생성은 120ms 디바운싱으로 분리해 부드러운 인터랙션을 유지합니다.

---

## 6. 릴리스 노트

### v1.0.0.3
- **로컬 `stdio` MCP 서버 추가 (`color_navi_mcp.exe`):** 외부 네트워크 포트를 열지 않고 JSON-RPC 2.0(`stdin`/`stdout`)으로 AI 코딩 에이전트(Antigravity, Claude Code, Cursor, VS Code 등)와 연동할 수 있는 MCP 서버를 추가했습니다.
  - **8개 도구:** `recommend_palette`, `recommend_from_logo`, `resolve_controls`, `export_tokens`(원자적 파일 저장 지원), `import_tokens`, `check_contrast`, `studio_get_state`, `studio_apply_state`
  - **2개 리소스:** `color-navi://psychology-wheel`, `color-navi://templates`
- **실행 중인 Studio 실시간 IPC 동기화:** 현재 사용자 세션 전용 로컬 Windows Named Pipe(`color_navi_studio_ipc_v1`) 브리지를 추가해, AI가 추천·가져오기한 팔레트와 상태를 실행 중인 `color_navi_studio.exe`에 즉시 반영(Undo 지원)할 수 있습니다.
- **공유용 Python MCP 클라이언트 및 E2E 테스트 추가 ([mcp_client/](mcp_client/README.md)):** 외부 패키지 의존성 없는 Python 3 클라이언트, MCP 설정 예시, 5종 포맷 Export/Import 왕복·보안·실시간 Studio 동기화 E2E 테스트 스위트를 공개했습니다.
- **릴리스 패키지 및 난독화 안정성 개선:** 릴리스 ZIP에 `color_navi_studio.exe`와 `color_navi_mcp.exe`를 함께 패키징하며, 난독화 환경에서 JSON/TypeScript Export 직렬화 호환성을 개선했습니다.

---

## 7. 라이선스

본 프로젝트는 **독점 무료 프리웨어(Proprietary — Freeware)**로 제공됩니다.

> **Copyright © 2026 길재소프트 주식회사 (GIRJAESOFT Co., Ltd.). All rights reserved.**  
> https://girjaesoft.com

1. **저작권 귀속:** 본 소프트웨어(`Color Navi`, `Color Navi Studio`) 및 관련 바이너리에 대한 모든 저작권과 지식재산권은 **길재소프트 주식회사 (GIRJAESOFT Co., Ltd.)**에 귀속됩니다.
2. **무료 사용 및 제한 사항:** 개인 및 기업 사용자는 본 소프트웨어를 **무료로 사용**할 수 있습니다. 단, 저작권자의 사전 서면 허가 없이 무단 재배포, 재판매, 변조, 역공학(디컴파일·디스어셈블)하는 행위는 금지됩니다.
3. **Export 산출물의 자유로운 사용:** 본 소프트웨어의 Export 기능으로 생성된 색상 코드 및 토큰 파일(`CSS`, `TypeScript`, `JSON`, `WPF XAML`, `C++ Header`)은 상업·비상업 프로젝트에서 별도의 저작권 제한 없이 자유롭게 사용·수정·배포할 수 있습니다.

*본 소프트웨어는 "있는 그대로(AS IS)" 제공되며, 명시적 또는 묵시적인 어떠한 보증도 하지 않습니다.*

---

# Color Navi (English)

[한국어](#color-navi-색나비) | [English](#1-background)

---

## 1. Background

### Slogan
> **"All GUI control state colors, at once."**

### Meaning of the Name: `Navigator` + `Navi` (Butterfly)
**Color Navi** layers two complementary images into a single name:

- **`Navigator`:** A precise guide that helps you find brand-harmonious colors across the asymmetric 3D OKLCH color space.
- **`Navi` (나비, Korean for *butterfly*):** A butterfly spreading its wings and gliding freely across color space.

While keeping a clean geometric icon structure (**square cross-section + grid + inner circle**), the Color Navi control lets you move freely through OKLCH space to find the exact color you want quickly.

---

## 2. Why Color Navi?

Whenever a team builds a new desktop, embedded, or web application—or adopts a new brand or device lineup—the same UI color problems appear every time:

- **Repetitive, subjective state color design:** A single GUI control can have many states (`disabled`, `readonly`, `active`, `selected`, `coselected`, `recommended`, `warning`, `error`, `badge`, `hover`, `focused`). Picking each color manually leads to inconsistent palettes and high maintenance cost.
- **Light / Dark theme & readability regressions:** Slightly shifting a background or surface color can easily break WCAG text contrast and make labels hard to read.
- **Loss of separation on overlapping controls:** When a Button or TextBox sits on top of a ListView—or a ComboBox dropdown opens over a container—preserving visual hierarchy without exploding derived tokens is difficult.
- **Multi-platform token synchronization:** Manually transcribing the same palette into WPF (XAML), C++ (MFC/DirectX), web (CSS/TypeScript), and JSON specifications is slow and error-prone.

---

## 3. Solution

**Color Navi** extracts **`Primary`** and **`Accent`** colors directly from a **company or device logo (`.svg`, `.png`)** and uses the perceptually uniform **OKLCH color space** to mechanically recommend **16 base colors and per-state GUI Common Control colors**.

1. **Start from a logo or mood:** Automatically extract BI seed colors from an `.svg` / `.png` logo, or choose key colors via the Psychology Color Wheel, 2D Color Plane, or direct HEX/RGB input.
2. **Mechanical recommendation with guaranteed contrast:** Automatically derive 16 base colors (7 `surface_*` + 7 `font_*` + 2 `border_*`) and per-state colors for 11 built-in Common Controls from `Primary`, `Accent`, `Light BG`, and `Dark BG`.
3. **Intuitive fine-tuning:** Use the recommended colors as-is or fine-tune any token in OKLCH space with the `Color Navi` control, preserving preferences via `Auto`, `Offset`, and `Locked` dependency modes.
4. **Full Export & Import roundtrip:** Export ready-to-use tokens to CSS, TypeScript, JSON, WPF XAML, and C++ headers—and import them back anytime to continue editing.

---

## 4. Features

### Key Colors & Logo Color Recommendation
- **Logo-based recommendation (`Recommend Colors...`):** Extracts `Primary` and `Accent` colors from `.svg` / `.png` logos and derives matching Light/Dark backgrounds.
- **Psychology Color Wheel & 2D Color Plane popup:** Features an 8-family × 3-ring Psychology Wheel (24 emotional keywords) and a 2D Color Plane (12 hues + neutral column × 7 lightness rows) with a live chroma intensity slider. Light/Dark background pickers also provide 4 quick Primary-derived lightness swatches and an `Auto from Primary` reset.
- **Direct HEX / RGB input & P/A swap:** Directly enter `HEX` or `R`, `G`, `B (0–255)` for all four key colors, and drag-and-drop `Primary` and `Accent` cards to swap them.

### 16 Base Colors & 3-Layer Common Control Studio
- **16 Base Colors + 3-state dependency:** Each card centers the `Color Navi` icon and displays `Auto`, `Offset`, and `Locked` buttons side-by-side. When a surface color is tuned, any paired `Auto` font automatically re-links for high WCAG contrast.
- **3-Layer contrast shift & 3-step UX:** Maintains a single color per control (no `_overlapped` token sprawl) using Light/Dark per-layer lightness shifts (`Darker / Keep / Lighter`, `ΔL ∈ [0, 0.08]`) across `Layer 0 (Container)`, `Layer 1·2 (Interactive & Track)`, and `Layer 3 (Overlay / ComboBox Dropbox)`, guided through `[1. Layer Contrast]` → `[2. Control States]` → `[3. All Controls]`.
- **Declarative control extensibility & custom states:** Register additional controls without touching engine code via `built_in_templates.json` (11 built-in controls) or `custom/*.json`. In Step 2, use the editable ComboBox to pick unassigned standard states or add custom states (protected by identifier whitelist validation).

### Export / Import, MCP Server, Security & Reusability
- **5-format Export & Import roundtrip:** Export `CSS Variables (.css)`, `TypeScript (.ts)`, `JSON Tokens (.json)`, `WPF XAML (.xaml)`, and `C++ Header (.h)` with atomic file replacement (`File.Move`), and restore full studio state via `Import...`.
- **Local `stdio` MCP Server & Live Studio Sync (`color_navi_mcp.exe`):** Without opening any network ports, AI coding agents (Antigravity, Claude Code, Cursor, etc.) can call OKLCH palette recommendation, logo extraction, control resolution, token Export/Import, and WCAG contrast tools over `stdio` JSON-RPC 2.0—and push palettes live into an open `color_navi_studio.exe` window via a current-user-only Windows Named Pipe (`color_navi_studio_ipc_v1`). See [mcp_client/](mcp_client/README.md) for configuration examples and the zero-dependency Python E2E test suite.
- **Defense-in-Depth security:** Pure data parsing with zero code execution (no `XamlReader`), XML DTD/XXE prohibition (`DtdProcessing.Prohibit`, `XmlResolver = null`), file size caps (2 MB for code / 10 MB for logos), JSON depth cap (`MaxDepth = 16`), regex match timeouts (`500ms`), and strict state identifier whitelisting (`^[a-z][a-z0-9_]{1,23}$`, blocking `__` and reserved keywords).
- **Standalone WPF library & bilingual UI:** The `color_navi` library has zero external NuGet dependencies (.NET 9 / WPF) and can be referenced directly by external WPF applications, while the studio supports live Korean/English switching.

---

## 5. Core Technologies

### A. OKLCH-Based Color Recommendation Engine

1. **Pure OKLab / OKLCH Math Engine (`color_navi/oklch_math.cs`)**
   - Pure C# implementation of Björn Ottosson's OKLab/OKLCH conversion formulas with zero external dependencies.
   - **24-step binary-search sRGB Gamut Clamping:** Preserves perceptual lightness (`L`) and hue (`H`) while clamping chroma (`C`) cleanly inside the sRGB boundary.
   - **WCAG 2.1 contrast engine:** Computes relative luminance and contrast ratio (1–21) and automatically adjusts `L` to meet target ratios (`5.5:1`, `4.5:1`, `3.0:1`, `2.5:1`).

2. **Logo BI Color Extraction Pipeline (`color_navi_studio/control_template/logo_color_extractor.cs`)**
   - **PNG:** Downsamples up to `128×128` → removes low-alpha (`< 0.85`) noise → BFS background masking from borders within OKLab distance `≤ 0.045` → separates chromatic pixels (`C ≥ 0.035`, `L ∈ [0.08, 0.94]`).
   - **SVG:** DTD-prohibited XML/CSS parser collects `fill`, `stroke`, `stop-color`, and `<style>` rules weighted by shape geometry.
   - **OKLab K-Means++ clustering & scoring:** Up to 6 clusters (10 iterations) → merges clusters within `ΔE_OK ≤ 0.05` → scores candidates by $\sqrt{\text{areaRatio}} \times f_{\text{Chroma}} \times f_{\text{Lightness}}$ to pick `Primary`, then selects `Accent` (`C ≥ 0.05`, hue distance `≥ 38°`) or synthesizes a tone-in-tone `+150°` `Accent` for monochrome logos.

3. **16-Color Palette, 3-State Dependency & 3-Layer Engine (`color_recommender.cs`, `control_catalog.cs`)**
   - Derives `Light BG (L=0.985)` and `Dark BG (L=0.18)` directly from Primary's `(H, C)`.
   - Automatically separates `Warning (78°)` and `Error (26°)` hues when within `22°` of `Primary` (raising palette warnings) and computes `Recommended` at the semantic-safe midpoint hue between `Primary` and `Accent`.
   - Evaluates `AUTO`, `OFFSET` (`ΔL, ΔC, ΔH`), and `LOCKED` dependencies and applies `Layer 0 / 1·2 / 3` lightness shifts to control slots.

### B. Fine-Tuning in OKLCH Space with the `Color Navi` Control

1. **Spatial Coordinates & Cockpit Interaction (`color_navi/color_navi.cs`, `color_navi.xaml`)**
   - **Square Stage (`216×216`):** Drag the inner circle to move across the vertical slice (`L × C`) with **spring-back** return on release; rotate the rim or scroll the mouse wheel to adjust the hue orbit (`H`).
   - **Step Density Handle (`>`):** Drag horizontally to select 4 grid densities (`3×3` zoomed-in fine step to `8×8` wide step). Hold `Shift` for `0.35×` precision mode.
   - **Synchronized Visual Instruments:** Directly click or drag on the **Vertical Slice (`L × C`)**, **36-segment Orbit Ring (`H`)**, or **2D Unfolded OKLCH Space (`H 0°–360° × L`)**.
   - **Safe Reset & Keyboard Shortcuts:** Double-click or hold the bottom-left `↺` handle for 0.5s to reset to Auto; use Arrow keys (`L`/`C`), `[`/`]` or `-`/`+` (`H`), `Ctrl+Z` (Undo), and `Esc` (Close).

2. **Flicker-Free Real-Time WPF Rendering**
   - Reuses `WriteableBitmap` instances and pixel buffers, and precomputes the `144×40` 2D map max-chroma & trigonometric LUT once to eliminate per-frame gamut searches.
   - Persists all 36 orbit-ring `PathGeometry` segments and canvas shapes across frames (zero `Children.Clear()` churn) and updates live preview brushes in-place without rebuilding visual trees.
   - Coalesces live drag refreshes to `DispatcherPriority.Render` frames and debounces large export code generation (120ms) for smooth responsiveness.

---

## 6. Release Notes

### v1.0.0.3
- **Added local `stdio` MCP server (`color_navi_mcp.exe`):** Exposes Color Navi capabilities over `stdin`/`stdout` JSON-RPC 2.0 with zero open network ports for AI coding agents (Antigravity, Claude Code, Cursor, VS Code, etc.).
  - **8 Tools:** `recommend_palette`, `recommend_from_logo`, `resolve_controls`, `export_tokens` (with atomic file output), `import_tokens`, `check_contrast`, `studio_get_state`, `studio_apply_state`
  - **2 Resources:** `color-navi://psychology-wheel`, `color-navi://templates`
- **Live Studio IPC Synchronization:** Added a current-user-only local Windows Named Pipe bridge (`color_navi_studio_ipc_v1`) so palettes and state changes from MCP tools apply live to an open `color_navi_studio.exe` window with Undo support.
- **Public Python MCP Client & E2E Test Suite ([mcp_client/](mcp_client/README.md)):** Added a zero-dependency Python 3 stdio client, example MCP host config, and E2E tests covering all 5 export/import formats, security checks, and live Studio sync.
- **Release Packaging & Obfuscation Hardening:** Bundled both `color_navi_studio.exe` and `color_navi_mcp.exe` into the release ZIP and eliminated anonymous-type JSON serialization issues under obfuscation.

---

## 7. License

This software is provided as **Proprietary Freeware**.

> **Copyright © 2026 GIRJAESOFT Co., Ltd. (길재소프트 주식회사). All rights reserved.**  
> https://girjaesoft.com

1. **Ownership:** All copyrights and intellectual property rights in this software (`Color Navi`, `Color Navi Studio`) and its distributed binaries remain the exclusive property of **GIRJAESOFT Co., Ltd.**
2. **Freeware Use & Restrictions:** Both individuals and organizations may use this software **free of charge**. Unauthorized redistribution, resale, modification, or reverse engineering (including decompilation or disassembly) without prior written permission from GIRJAESOFT Co., Ltd. is prohibited.
3. **Unrestricted Use of Exported Output:** Color code and token files generated via the Export feature (`CSS`, `TypeScript`, `JSON`, `WPF XAML`, `C++ Header`) may be freely used, modified, and distributed in both commercial and non-commercial projects without restriction.

*This software is provided "AS IS", without warranty of any kind, express or implied.*
