# Fork 維護說明

本 repo fork 自 [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills)，沿用 MIT License 與完整 Git 歷史。

## 為什麼維護 fork

- 追蹤官方 GSAP 技能包上游更新，搭配網頁動效與程式化影片專案使用。
- 補齊 Windows-first 維護驗證、SKILL.md frontmatter 合約測試、安全掃描留痕與三水位追蹤。

## 與上游的差異

| 項目 | 類型 | 說明 |
| --- | --- | --- |
| `README.md` / `README.en.md` | 調整／移動 | 上游英文 `README.md` 移至 `README.en.md`，新增繁中入口 `README.md` |
| `AGENTS.md` | 微調 | 附加 Fork Maintenance 段落（保留上游全文） |
| `.gitignore` | 微調 | 附加維護工具與報告檔忽略規則 |
| `FORK.md` / `NOTICE.md` / `ROADMAP.md` / `CONTRIBUTING.md` / `SECURITY.md` / `REVIEW.md` / `CODE_OF_CONDUCT.md` / `.gitattributes` / `.editorconfig` / `pyproject.toml` | 新增 | 治理、編輯設定與安全掃描紀錄 |
| `docs/{DECISIONS,DEVELOPMENT,UPSTREAM,DIVERGENCE}.md` | 新增 | 決策、開發、上游同步與 5 欄分岔追蹤 |
| `tools/{check_links,check_upstream_updates,check_divergence}.py`、`tools/upstream_baseline.json`、`tools/dev_check.ps1` | 新增 | 連結檢查、上游三水位追蹤、分岔登記檢查與 Windows gate |
| `tests_fork/test_fork_tools.py` | 新增 | `SKILL.md` frontmatter、連結、分岔檢查與治理合約測試 |
| `.cursor/rules/no-upstream-pr.mdc`、`.github/`（含 `ISSUE_TEMPLATE/config.yml` 與 `pull_request_template.md`） | 新增 | 防誤推上游規則、Windows CI、CodeQL、Upstream check、Dependabot |

上游原有的 `CLAUDE.md`、`GEMINI.md` 與 `examples/` 保持不動，以降低同步衝突。
