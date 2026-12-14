@echo off
setlocal
pushd "%~dp0..\.." || exit /b 1
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
python review/editions/volumes.py --local-format %*
set result=%ERRORLEVEL%
popd
exit /b %result%
