# Decisions

## 2026-12-29：建立維護 Fork 並記錄 `examples/nuxt/package.json` 檢閱結果

- 採用 MIT 上游 `greensock/gsap-skills` 作為純文件技能追蹤來源。
- `verify_agent_skill_pack_safety.py` 命中 `examples/nuxt/package.json` 的 `"postinstall": "nuxt prepare"`；人工確認為標準 Nuxt 4 scaffold，決定保留原檔以維持上游同步乾淨，但在 CI 絕不對 `examples/*` 執行 `npm install`。
- 保留上游 `CLAUDE.md`、`GEMINI.md`，僅於 `AGENTS.md` 附加 Fork Maintenance 段落，避免不必要同步衝突。
