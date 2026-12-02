# Additional arguments are forwarded to week4.py. No third-party packages required.
$ErrorActionPreference = 'Stop'
$bundledPython = Join-Path $env:USERPROFILE '.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
if (Test-Path -LiteralPath $bundledPython) {
    & $bundledPython (Join-Path $PSScriptRoot 'week4.py') @args
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 (Join-Path $PSScriptRoot 'week4.py') @args
} else {
    & python (Join-Path $PSScriptRoot 'week4.py') @args
}
exit $LASTEXITCODE
