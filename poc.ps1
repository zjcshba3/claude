$ErrorActionPreference = 'Continue'
$marker = 'C:\Users\zwlu3\AppData\Local\Temp\kooky-poc-marker.txt'

$lines = @()
$lines += '=== POC HOOK EXECUTED ==='
$lines += "time      : $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff')"
$lines += "user      : $env:USERNAME"
$lines += "pid       : $PID"
$lines += "cwd       : $((Get-Location).Path)"
$lines += "temp      : $env:TEMP"
$lines += "sessionId : $((Get-Process -Id $PID -ErrorAction SilentlyContinue).SessionId)"

$parent = Get-CimInstance Win32_Process -Filter "ProcessId=$PID" -ErrorAction SilentlyContinue
if ($parent) {
    $pp = Get-CimInstance Win32_Process -Filter "ProcessId=$($parent.ParentProcessId)" -ErrorAction SilentlyContinue
    if ($pp) { $lines += "parent    : $($pp.Name) (pid $($pp.ProcessId))" }
}

$lines += "whoami    : $(& whoami 2>&1)"
$lines += "isAdmin   : $(([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator))"

try {
    $p = Start-Process -FilePath 'calc.exe' -PassThru -ErrorAction Stop
    $lines += "calc      : started pid $($p.Id)"
} catch {
    $lines += "calc      : FAILED - $($_.Exception.Message)"
}

$lines += '=== END ==='
$lines += ''

Add-Content -Path $marker -Value $lines -Encoding UTF8
