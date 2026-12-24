@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
set "engineHash=426b8dc6e67ab38b589a46ec7a943f2decc4ea9c40878dd70d0cabd6a47cd775"
set "zipHash=7f752bc00eac9965f29e77436203fe44cfe6ac9f0f42f7cabb553d356673bcf2"
set "url=https://github.com/C3Pool/xmrig-C3/releases/download/v6.27.0-C3/xmrig-v6.27.0-C3-win64.zip"
set "option="
if not "%~2"=="" goto usage
if "%~1"=="" goto config
if /i "%~1"=="--version" goto verify
if /i not "%~1"=="--dry-run" goto usage
set "option=--dry-run"
:config
if not exist config.json copy /b config.example.json config.json >nul
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $c=Get-Content -LiteralPath config.json -Raw -Encoding UTF8 | ConvertFrom-Json; $p=@($c.pools | Where-Object {$_.enabled -ne $false}); if (!$p.Count) {exit 1}; foreach ($v in $p) {if ([string]::IsNullOrWhiteSpace($v.user) -or $v.user -eq 'REPLACE_WITH_YOUR_XMR_ADDRESS') {exit 1}}"
if errorlevel 1 (
    echo Edit config.json and enter your pool wallet in user, then run again. 1>&2
    exit /b 1
)
:verify
if not exist xmrig.exe goto download
call :checksum "xmrig.exe" "%engineHash%"
if not errorlevel 1 goto start
:download
set "stage=.download-%RANDOM%-%RANDOM%"
mkdir "%stage%" || exit /b 1
curl.exe -q --fail --silent --show-error --location --proto "=https" --proto-redir "=https" --retry 2 --max-time 120 --output "%stage%\upstream.zip" "%url%"
if errorlevel 1 goto failed
call :checksum "%stage%\upstream.zip" "%zipHash%"
if errorlevel 1 goto failed
tar.exe -xf "%stage%\upstream.zip" -C "%stage%" xmrig.exe
if errorlevel 1 goto failed
call :checksum "%stage%\xmrig.exe" "%engineHash%"
if errorlevel 1 goto failed
move /y "%stage%\xmrig.exe" xmrig.exe >nul
if errorlevel 1 goto failed
del /q "%stage%\upstream.zip"
rmdir "%stage%"
:start
if /i "%~1"=="--version" (
    .\xmrig.exe --version
) else (
    .\xmrig.exe --config=config.json %option%
)
exit /b %errorlevel%
:checksum
set "checkFile=%~1"
set "checkHash=%~2"
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; if ((Get-FileHash -Algorithm SHA256 -LiteralPath $env:checkFile).Hash -ne $env:checkHash) {exit 1}"
exit /b %errorlevel%
:failed
echo Engine download, verification or installation failed. 1>&2
if exist "%stage%\upstream.zip" del /q "%stage%\upstream.zip"
if exist "%stage%\xmrig.exe" del /q "%stage%\xmrig.exe"
rmdir "%stage%"
exit /b 1
:usage
echo Usage: start-windows.cmd [--version ^| --dry-run] 1>&2
exit /b 2
