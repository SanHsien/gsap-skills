# REVIEW.md

## 2026-12-29 初次 Fork 安全與授權覆核

- **基準版本**：`greensock/gsap-skills` `main` `aed9cfd3277740755f6bfc1155c7aa645403b760`（PR 35、issue 36）
- **授權**：`MIT`（見 [`LICENSE`](LICENSE)）
- **靜態安檢**：執行 `verify_agent_skill_pack_safety.py --pack C:\GitHub\gsap-skills`（掃描 59 個檔案、未掃描 0 個）：
  - `FAIL [INSTALL-EXEC] examples/nuxt/package.json (/scripts/postinstall)` — 內容為標準 Nuxt 4 scaffold 的 `"postinstall": "nuxt prepare"`。已逐行檢閱 `examples/nuxt/package.json`（僅含 `gsap`、`nuxt`、`vue`、`vue-router`），無外部下載或可疑指令。
  - `REVIEW [DYNAMIC-EXEC] .git/hooks/pre-receive.sample (line 14)` — Git 預設範例 hook（未啟用）。
  - 所有 8 份 `skills/*/SKILL.md` 皆 0 FAIL、0 REVIEW。
- **處置**：保留 `examples/nuxt/package.json` 原貌不修改，CI 與維護流程絕不執行 `npm install`；`dependabot.yml` 僅追 `github-actions` 並加註 freshness waiver。
