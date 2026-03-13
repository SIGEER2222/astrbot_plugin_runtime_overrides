@echo off
setlocal
set "REPO_DIR=C:\Users\Sigeer\.codex\memories\astrbot_plugin_runtime_overrides_repo\.git"
set "WORK_TREE=%~dp0"
if "%WORK_TREE:~-1%"=="\" set "WORK_TREE=%WORK_TREE:~0,-1%"
git --git-dir="%REPO_DIR%" --work-tree="%WORK_TREE%" %*
