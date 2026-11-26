@echo off
rem Starts ClipKit and opens it in your browser. Nothing is installed: everything is in this folder.
setlocal
set "ROOT=%~dp0"
set "PATH=%ROOT%bin;%PATH%"
set "PYTHONNOUSERSITE=1"
set "PYTHONHOME="
set "PYTHONPATH="
cd /d "%ROOT%app"
start "" "%ROOT%python\pythonw.exe" -m studio.launch
