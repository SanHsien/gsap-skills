# REVIEW.md

## 2026-12-29 初次 Fork 安全與授權覆核

- **基準版本**：`greensock/gsap-skills` `main` `aed9cfd3277740755f6bfc1155c7aa645403b760`（PR 35、issue 36）
- **授權**：`MIT`（見 [`LICENSE`](LICENSE)）
- **靜態安檢**：執行 `verify_agent_skill_pack_safety.py --pack C:\GitHub\gsap-skills`（掃描 59 個檔案、未掃描 0 個）：
  - `FAIL [INSTALL-EXEC] examples/nuxt/package.json (/scripts/postinstall)` — 內容為標準 Nuxt 4 scaffold 的 `"postinstall": "nuxt prepare"`。已逐行檢閱 `examples/nuxt/package.json`（僅含 `gsap`、`nuxt`、`vue`、`vue-router`），無外部下載或可疑指令。
  - `REVIEW [DYNAMIC-EXEC] .git/hooks/pre-receive.sample (line 14)` — Git 預設範例 hook（未啟用）。
  - 所有 8 份 `skills/*/SKILL.md` 皆 0 FAIL、0 REVIEW。
- **處置**：保留 `examples/nuxt/package.json` 原貌不修改，CI 與維護流程絕不執行 `npm install`；`dependabot.yml` 僅追 `github-actions` 並加註 freshness waiver。

## 2026-12-30 深度程式碼、安全與維護審查

### 已發現並修復項目

- **[Low] 維護工具邊界、lint 與契約覆蓋不足**（`tools/check_links.py`、`tools/check_divergence.py`、`.gitignore`、`tests_fork/test_fork_tools.py`）
  - `check_links.py` 未忽略 fenced code block 內的範例連結，且圖片語法會同時命中 `LINK_PATTERN` 與 `IMAGE_PATTERN` 導致重複計數。
  - `check_divergence.py` 有 5 項 `ruff` 告警（`PLW1510`、`FURB188` ×2、`ISC004`、`FURB105`）。
  - `.gitignore` 漏列 `.ruff_cache/`。
  - `tests_fork/test_fork_tools.py` 缺少外掛 manifest JSON、`logo` 路徑、`skills/llms.txt` 完整性與 8 份 `SKILL.md` 相對連結檢查。
  - 修法：補上 `_FENCED_CODE_RE` 與負向回顧 `(?<!\!)`、清零上述 5 項 `ruff` 告警、`.gitignore` 補 `.ruff_cache/`（已同步 `docs/DIVERGENCE.md`），並新增上述回歸與契約測試。
  - 狀態：**Fixed in `a042795` (`2026-12-30`)**

### 上游既有風險與維持原狀之設計邊界

- **外掛與技能清單一致性**：已驗證 `.claude-plugin/{plugin,marketplace}.json`、`.cursor-plugin/{plugin,marketplace}.json` 皆為合法 JSON，`.cursor-plugin/plugin.json` 所指 `logo`（`./assets/gsap-icon-inverted.svg`）存在；`skills/llms.txt` 完整收錄全部 8 個技能目錄（`gsap-core`、`gsap-frameworks`、`gsap-performance`、`gsap-plugins`、`gsap-react`、`gsap-scrolltrigger`、`gsap-timeline`、`gsap-utils`），各 `SKILL.md` 皆具備 frontmatter 且無斷裂相對連結。
- **範例專案依賴邊界**：`examples/nuxt/package.json` 保留標準 `"postinstall": "nuxt prepare"`；`examples/react/package.json` 已於 `8f11aed` 升至 `vite ^6.4.6`。CI 絕不對 `examples/*` 執行 `npm install`。
- **既有工具 `ruff` 提醒**：`tools/check_upstream_updates.py` 仍有非本次範圍之風格告警（`FURB162`、`RUF007`、`BLE001` 等），未影響執行。

### 驗證紀錄（`2026-12-30`）

- `pwsh -NoProfile -File tools/dev_check.ps1`：`check_links.py` `20` 份維護文件 `0` 缺檔、`check_divergence.py` `5/5` 相符、`tests_fork` `7` 項全過。
- `python -m ruff check tools/check_links.py tools/check_divergence.py tests_fork/test_fork_tools.py`：`All checks passed!`
- `cp1252` 模擬（`PYTHONIOENCODING=cp1252`、`PYTHONUTF8=0`）：`check_links.py` 與 `check_divergence.py` 均 exit `0`。
- 遠端告警狀態：Dependabot open alerts `0`、Code Scanning open alerts `0`。
