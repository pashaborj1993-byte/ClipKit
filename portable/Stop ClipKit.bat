@echo off
rem Closes ClipKit (the program running in the background from this folder).
powershell -NoProfile -ExecutionPolicy Bypass -Command "$r = (Resolve-Path '%~dp0python').Path; Get-CimInstance Win32_Process | Where-Object { $_.ExecutablePath -and $_.ExecutablePath.StartsWith($r, [StringComparison]::OrdinalIgnoreCase) } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force }"
echo ClipKit is closed.
timeout /t 2 >nul
