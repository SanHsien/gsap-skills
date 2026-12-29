# GSAP AI Skills（繁中維護 Fork）

**繁體中文** · [English (Upstream README)](README.en.md)

> 本 repo fork 自 [`greensock/gsap-skills`](https://github.com/greensock/gsap-skills)（MIT License），保留上游完整 `skills/` 與 `examples/` 內容與 Git 歷史。維護差異見 [`FORK.md`](FORK.md) 與 [`docs/DIVERGENCE.md`](docs/DIVERGENCE.md)。

## 內容

官方 GSAP（GreenSock Animation Platform）AI 技能包（8 個技能，符合 [Agent Skills](https://agentskills.io) 格式），涵蓋核心 API、Timeline、ScrollTrigger、Plugins、React/Vue/Svelte、Vanilla JS 與效能調校。

本 fork 補齊 Windows 維護檢查（`tools/dev_check.ps1`）、技能 frontmatter 合約測試、連結檢查、CodeQL、Dependabot 與上游 commit／PR／issue 三水位追蹤。

## 驗證

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python tools/check_upstream_updates.py --strict
```

安全掃描與人工檢閱紀錄見 [`REVIEW.md`](REVIEW.md)。完整上游安裝與技能說明請見 [`README.en.md`](README.en.md)。
