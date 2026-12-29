# Decisions

## 2026-12-29：建立維護 Fork 並記錄 `examples/nuxt/package.json` 檢閱結果

- 採用 MIT 上游 `greensock/gsap-skills` 作為純文件技能追蹤來源。
- `verify_agent_skill_pack_safety.py` 命中 `examples/nuxt/package.json` 的 `"postinstall": "nuxt prepare"`；人工確認為標準 Nuxt 4 scaffold，決定保留原檔以維持上游同步乾淨，但在 CI 絕不對 `examples/*` 執行 `npm install`。
- 保留上游 `CLAUDE.md`、`GEMINI.md`，僅於 `AGENTS.md` 附加 Fork Maintenance 段落，避免不必要同步衝突。

## 2026-12-30：React 範例的 vite 升到 6.4.6

- `examples/react/package.json` 的 `^5.4.10` 有已知漏洞，照著範例安裝的人會裝到。改成 `^6.4.6`，這是最小的已修正版本，`@vitejs/plugin-react` 4.7.0 也支援。
- 在 repo 外的暫存資料夾安裝並執行 `npm run build` 成功，`npm audit` 為 0。CI 仍不安裝任何範例。
- 重審條件：上游自行升級 vite 時，改用上游版本。
