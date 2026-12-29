# Development

## 環境與驗證

需要 Python 3.11+ 與 PowerShell 7（Windows 11）。

```powershell
pwsh -NoProfile -File tools/dev_check.ps1
python tools/check_upstream_updates.py --strict
```

CI 僅在 `windows-latest` 執行連結檢查與 `tests_fork` 合約測試，不安裝任何 Node 套件或執行 `examples/*`。
