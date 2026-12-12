<#
.SYNOPSIS
    Updates an EV3 brick connected by USB to the official LEGO firmware 1.10E.

.DESCRIPTION
    Uses the official LEGO "EV3 Device Manager" helper service
    (installed from https://ev3manager.education.lego.com/) and performs the
    same calls as the EV3 Device Manager web page: find the brick, read its
    firmware version, send the firmware, follow the progress.

    Requirements: EV3 Device Manager installed, fresh batteries in the brick,
    brick switched on and connected with the USB cable (mini-USB port "PC").

.PARAMETER CheckOnly
    Only shows the brick name and firmware version.

.PARAMETER Force
    Installs even if the brick already reports 1.10E, without asking.
#>
param(
    [switch]$CheckOnly,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$base = 'https://localhost:50352/brickServer/1/'
$configUrl = 'https://config.api.education.lego.com/v1/ev3_edu/web/1.0.0/en-us'
$fallbackFirmwareUrl = 'https://le-www-live-s.legocdn.com/ev3/firmware/ev3-image-1.10e.bin'
$recoveryDeviceId = '12345SEJS'

function Invoke-Helper([string]$path, [string]$method = 'GET') {
    $curlArgs = @('-sk', '-X', $method, '-w', "`n%{http_code}", "$base$path")
    if ($method -eq 'PUT') { $curlArgs = @('-sk', '-X', 'PUT', '-H', 'Content-Length: 0', '-w', "`n%{http_code}", "$base$path") }
    $raw = (& curl.exe @curlArgs) -join "`n"
    $lines = $raw -split "`n"
    $code = [int]$lines[-1]
    $body = ($lines[0..($lines.Count - 2)] -join "`n").Trim()
    $json = $null
    if ($body) { try { $json = $body | ConvertFrom-Json } catch { } }
    [pscustomobject]@{ Code = $code; Json = $json; Body = $body }
}

# 1. Helper service
$svc = Get-Service EV3DeviceManager -ErrorAction SilentlyContinue
if (-not $svc) { throw 'EV3 Device Manager is not installed. Install it from https://ev3manager.education.lego.com/' }
if ($svc.Status -ne 'Running') {
    Write-Host 'Starting the EV3 Device Manager service (Windows asks for administrator approval)...'
    # On PCs with Hyper-V/WSL/Docker, WinNAT may reserve port 50352 and the service stops at once.
    # Stopping WinNAT briefly frees the port; the service keeps it after WinNAT restarts.
    $start = 'Start-Service EV3DeviceManager'
    if (Get-Service winnat -ErrorAction SilentlyContinue | Where-Object Status -eq 'Running') {
        $start = 'net stop winnat; Start-Service EV3DeviceManager; net start winnat'
    }
    Start-Process powershell.exe -Verb RunAs -Wait -ArgumentList '-NoProfile', '-Command', $start
}
$deadline = (Get-Date).AddSeconds(30)
do { Start-Sleep 1; $v = Invoke-Helper 'version' } until ($v.Code -eq 200 -or (Get-Date) -gt $deadline)
if ($v.Code -ne 200) { throw 'The EV3 Device Manager service does not respond on port 50352.' }
Write-Host "Helper service version: $($v.Json.version)"

# 2. Brick
Write-Host 'Waiting for the brick: switch it on and connect the USB cable...'
$deadline = (Get-Date).AddMinutes(5)
do {
    $d = Invoke-Helper 'devices'
    $dev = @($d.Json.availableDevices) | Where-Object { $_.deviceId } | Select-Object -First 1
    if (-not $dev) { Start-Sleep 2 }
} until ($dev -or (Get-Date) -gt $deadline)
if (-not $dev) { throw 'No brick found within 5 minutes.' }
$id = $dev.deviceId
Write-Host "Brick found: $($dev.name) ($id)"

if ($id -ne $recoveryDeviceId) {
    $c = Invoke-Helper ("devices/$id" + '?connect=true') 'PUT'
    Start-Sleep 2
    $info = (Invoke-Helper "devices/$id").Json.connectedDeviceInfo
    $fw = $info.firmwareVersionString
    Write-Host "Brick name: $($info.name)   Firmware: $fw   Battery: $([math]::Round($info.batteryLevel * 100))%"
    $done = $CheckOnly -or ($fw -match '1\.10E' -and -not $Force)
    if ($done) {
        if (-not $CheckOnly) { Write-Host 'The brick already has firmware 1.10E.' }
        Invoke-Helper ("devices/$id" + '?connect=false') 'PUT' | Out-Null
        return
    }
    if ($info.batteryLevel -lt 0.5) { Write-Warning 'Battery below 50%: use fresh batteries or the rechargeable pack on its charger.' }
} else {
    Write-Host 'The brick is in firmware update mode.'
    if ($CheckOnly) { return }
}

# 3. Firmware URL from the official LEGO configuration
try { $fwUrl = (Invoke-RestMethod $configUrl).'app-specifics'.firmwarebinEM } catch { $fwUrl = $null }
if (-not $fwUrl) { $fwUrl = $fallbackFirmwareUrl }
Write-Host "Firmware: $fwUrl"

if (-not $Force) {
    $answer = Read-Host 'Install firmware 1.10E now? Do not unplug the cable or switch off the brick during the update (y/n)'
    if ($answer -notmatch '^[ysYS]') { return }
}

# 4. Update
$r = Invoke-Helper ("devices/$id/firmware?url=" + [uri]::EscapeDataString($fwUrl)) 'PUT'
if ($r.Code -ge 400) { throw "Update start refused (HTTP $($r.Code)): $($r.Body)" }
Write-Host 'Update started: the brick restarts in update mode.'
Start-Sleep 7

$errors = 'DownloadingImageFailed', 'FileNotFound', 'ImageVerificationFailed', 'DeviceNotFound', 'DeviceNotInRecoveryMode', 'Aborted'
$wait405 = 0
$last = ''
while ($true) {
    Start-Sleep 1
    $p = Invoke-Helper 'firmware'
    if ($p.Code -eq 405) {
        if (++$wait405 -gt 30) { throw 'The brick did not enter update mode.' }
        continue
    }
    if ($p.Code -ne 200 -or -not $p.Json) { throw "Unexpected reply (HTTP $($p.Code)): $($p.Body)" }
    $m = $p.Json.message
    if ($m -in $errors -or ($p.Json.Done -and $p.Json.Problems)) { throw "Update failed: $m" }
    $line = if ($m -eq 'DownloadingImage' -and $p.Json.bytesTotal) {
        '{0} {1:P0}' -f $m, ($p.Json.bytesSoFar / $p.Json.bytesTotal)
    } else { $m }
    if ($line -ne $last) { Write-Host $line; $last = $line }
    if ($m -eq 'StartingApplication') { break }
}
Write-Host 'Update complete. The brick restarts by itself; check Settings > Brick Info > Brick FW on the brick.'
