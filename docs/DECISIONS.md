# Decisions

## 2026-12-29：建立維護 Fork 並記錄 `examples/nuxt/package.json` 檢閱結果

- 採用 MIT 上游 `greensock/gsap-skills` 作為純文件技能追蹤來源。
- `verify_agent_skill_pack_safety.py` 命中 `examples/nuxt/package.json` 的 `"postinstall": "nuxt prepare"`；人工確認為標準 Nuxt 4 scaffold，決定保留原檔以維持上游同步乾淨，但在 CI 絕不對 `examples/*` 執行 `npm install`。
- 保留上游 `CLAUDE.md`、`GEMINI.md`，僅於 `AGENTS.md` 附加 Fork Maintenance 段落，避免不必要同步衝突。

## 2026-12-30：React 範例的 vite 升到 6.4.6

- `examples/react/package.json` 的 `^5.4.10` 有已知漏洞，照著範例安裝的人會裝到。改成 `^6.4.6`，這是最小的已修正版本，`@vitejs/plugin-react` 4.7.0 也支援。
- 在 repo 外的暫存資料夾安裝並執行 `npm run build` 成功，`npm audit` 為 0。CI 仍不安裝任何範例。
- 重審條件：上游自行升級 vite 時，改用上游版本。

## 2026-12-30：修正上游技能裡的錯誤教學，並看完未結的 PR 與 issue

上游自 2026-07-29 起沒有更新，但有多則「技能寫錯」的回報沒處理。助理照著寫會產生錯的程式，所以先在本 fork 修。

- 逐項用官方套件 `gsap` 3.15.0 核對：`ScrollTrigger.sort` 的原始碼是優先值大的在前；沒寫位置的動畫從第 1 秒開始，寫 `">"` 從第 0.5 秒開始；橫向捲動範例在瀏覽器跑過，捲到底剛好走完內容寬度。`Flip` 的 `scale`、`nested`，`Observer` 的預設類型，`scrollTo` 的欄位，都對過原始碼。Nuxt 與 Vue 範例只核對程式碼，沒有安裝執行。
- 修正內容自行撰寫，沒有套用上游未合併的 PR。感謝回報 #15、#18、#20、#21、#23 的使用者。橫向範例缺 `scrub: true` 是這次另外發現的。
- **延後**：補充 `easeReverse` 與 `gsap.ticker` 的說明（#21、#22，PR #32、#33）、統一入口技能（PR #9）。這些是新增內容，不是錯誤。
- **不採用**：安裝說明、代理設定檔與示範註解（PR #12、#24、#25、#27、#34）、無內容或與本 repo 無關的項目（#13、#14、#26、#35、#36）、安裝工具本身的問題（#16）、寫作風格建議（#28）。
- **已由本次修正涵蓋**：PR #8、#19、#29、#30、#31 回報的同類錯誤。PR #19 另外指出外掛技能的 4 處錯誤，核對後一併修正；其餘是補充說明，不採用。

**重審條件**：上游更新這些檔案，或要實際使用反向緩動、逐格動畫。

## 2026-12-30：減少不必要的 Actions 執行

維護者有 fork 因為推送時執行太多流程而被 GitHub 停用 Actions。本 fork 改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
