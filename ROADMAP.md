# 路線圖

> 本 repo 後續工作的單一真相源。做完一項，就在同一個 commit 刪掉那一列；新工作只加在這裡。

## 現況

`2026-12-29` fork 自 `greensock/gsap-skills`（`aed9cfd32777`，PR 35，issue 36），完成 Windows 維護骨架、SKILL.md frontmatter 合約測試、安全掃描與三水位追蹤。

## 近期：可以直接動手

| 項目 | 為什麼 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |

## 中期：等條件成立再做

| 項目 | 觸發條件 | 驗收方式 | 建議執行者 | 證據 |
| --- | --- | --- | --- | --- |
| 審查上游新增 commit／PR／issue | `Upstream check` 轉紅 | 更新 `docs/DECISIONS.md`、`docs/UPSTREAM.md` 與 `tools/upstream_baseline.json`；重跑 `verify_agent_skill_pack_safety.py` | 維護者 | `.github/workflows/upstream-check.yml` |

## 刻意不做

| 不做什麼 | 理由 | 什麼情況下重新考慮 |
| --- | --- | --- |
| 在 CI 中對 `examples/*` 執行 `npm install` | 本 fork 僅消費 `skills/` 純 Markdown 技能，且 `examples/nuxt/package.json` 含 `postinstall` 腳本 | 決定將範例納入執行期驗證且改採安全審查流程後 |
| 刪除上游 `CLAUDE.md` / `GEMINI.md` | 屬於上游多代理套件結構，刪除只會增加同步衝突 | 上游移除或重構 |

## 維護方式

自有 fork，直推 `main`（不對上游開 PR）。改動後跑 `pwsh -NoProfile -File tools/dev_check.ps1`。
