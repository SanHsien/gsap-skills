# Divergence

記錄本 fork 相對 `greensock/gsap-skills` 的差異：

| 路徑 | 類型 | 原因 |
| --- | --- | --- |
| `README.md` / `README.en.md` | 調整／移動 | 上游英文 README 改名 `README.en.md`，新增繁中入口 `README.md` |
| `AGENTS.md` | 擴充 | 附加 Fork Maintenance 段落 |
| `examples/react/package.json` | 修改 | vite 由 `^5.4.10` 改為 `^6.4.6`，避開已知漏洞（見 `DECISIONS.md`） |
| `.gitignore` | 擴充 | 忽略 Python 快取與維護工具報告檔 |
| `FORK.md`、`NOTICE.md`、`ROADMAP.md`、`CONTRIBUTING.md`、`SECURITY.md`、`REVIEW.md`、`docs/`、`tools/`、`tests_fork/`、`.cursor/`、`.github/` | 新增 | 艦隊標準維護骨架、安全掃描留痕與 Windows CI |

`skills/`、`CLAUDE.md`、`GEMINI.md` 與其他 `examples/` 均未改動。
