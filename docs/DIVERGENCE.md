# 分岔登記表

本檔登記本 fork（`SanHsien/gsap-skills`）對**上游持有檔案**的每一筆修改——上游原本就有這個檔案，本 fork 動了它。新增的維護檔案（上游沒有對應版本）不算分岔，清單見 [`FORK.md`](../FORK.md)。

本表由 [`tools/check_divergence.py`](../tools/check_divergence.py) 機器強制檢查（已接入 `tools/dev_check.ps1`、`ci.yml` 與 `upstream-check.yml`）：改動任何上游檔案必須在此補列，還原或與上游一致時移除該列，每列固定 5 欄。

| 上游檔案 | 上游原狀 | 本 fork 狀態 | 為什麼分岔 | 跟進上游時怎麼處理 |
| --- | --- | --- | --- | --- |
| `.gitignore` | Node、IDE、OS 與暫存檔忽略規則。 | 尾端新增 `# Fork maintenance` 區塊（`.venv/`、`.pytest_cache/`、`.ruff_cache/`、`__pycache__/`、`*.py[cod]`、`upstream-review-report.md`、`dependency-freshness-report.md`）。 | 維護工具與測試會產生 Python／ruff 快取與報告檔，不應入版控。 | 上游新增忽略規則時合併在 fork 區塊之上，保留 `# Fork maintenance` 區塊。 |
| `AGENTS.md` | 上游技能撰寫與結構指南。 | 保留上游全文，於尾端附加 `## Fork Maintenance (SanHsien/gsap-skills)` 段落。 | 集中說明本 fork 的驗證入口、上游追蹤與不跑 `npm install` 的邊界。 | 上游更新規範時人工合併，保留尾端 Fork Maintenance 段落。 |
| `README.md` | 上游英文 README。 | 改寫為繁體中文入口，連至 `README.en.md`、`FORK.md`、`REVIEW.md` 與驗證指令。 | 公開入口統一為繁體中文，保留上游原文於 `README.en.md`。 | 上游改 `README.md` 時，新產品內容同步貼至 `README.en.md`，並視需要摘要更新繁中入口。 |
| `README.en.md` | 不存在於此路徑；原文位於上游 `README.md`。 | 以 `git mv` 自上游 `README.md` 移入並保留原文（由 `RENAME_ALIASES` 追蹤）。 | 完整保留上游英文原文以便後續比對同步。 | 上游更新 `README.md` 時同步貼入本檔。 |
| `examples/react/package.json` | 上游基準 `aed9cfd` 之 React 範例套件版本宣告。 | `8f11aed` 將 `vite` 升至修補版 `6.4.6`（解決既有漏洞）。 | 啟用 Dependabot 告警後修補高風險範例依賴；CI 仍不對 `examples/*` 執行 `npm install`。 | 上游升到相同或更新版 `vite` 時採用上游版本並刪除此列。 |
| `skills/gsap-scrolltrigger/SKILL.md` | `refreshPriority` 寫成數字小的先更新；橫向捲動範例用了不存在的 `Max.max`，單位也不對。 | 改成數字大的先更新；範例改用像素位移 `x`，捲動長度跟著內容寬度，並補上 `scrub: true`。 | 照原文寫會得到相反順序或直接報錯（上游 issue #15、#18、#20）。 | 上游修好同一處時改用上游版本並刪除此列。 |
| `skills/gsap-timeline/SKILL.md` | 把 `">"` 寫成預設位置。 | 說明預設是接在整條時間軸的結尾。 | 動畫有重疊時，兩者的開始時間不同（上游 issue #21）。 | 同上。 |
| `skills/gsap-plugins/SKILL.md` | `Flip` 的 `scale` 寫成預設開啟、`nested` 說明不符；`Observer` 的預設類型漏了滾輪；`scrollTo` 列了不存在的 `element`。 | 四處都改成和套件原始碼一致。 | 照原文寫，選項不會生效或行為相反（上游 PR #19 指出）。 | 同上。 |
| `skills/gsap-frameworks/SKILL.md` | `type Plugins` 宣告兩次。 | 只留一次。 | TypeScript 會拒絕重複宣告（上游 issue #23）。 | 同上。 |
| `examples/nuxt/app/composables/useGSAP.ts` | 同一個重複宣告。 | 只留一次。 | 同上。 | 同上。 |
| `examples/nuxt/app/pages/index.vue` | 清理動畫寫在 `onMounted`。 | 改成 `onUnmounted`。 | 原本離開頁面時不會清理（上游 issue #23）。 | 同上。 |
| `examples/vue/main.js` | 匯入 `./App.vue`，但檔名是 `app.vue`。 | 匯入改成 `./app.vue`。 | 檔名大小寫不一致，在區分大小寫的環境會找不到檔案。 | 上游改檔名或匯入時採用上游版本並刪除此列。 |
