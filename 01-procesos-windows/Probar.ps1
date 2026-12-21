$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Hunt.ps1')
$events = @(Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'datos\otrf_metadatos.csv') -Encoding UTF8)
$results = @(Get-HuntCandidate -Events $events)
if ($events.Count -ne 884) { throw 'El numero de registros de origen no es 884.' }
if ($results.Count -ne 2) { throw 'Se esperaban dos candidatos en la muestra OTRF.' }
if (@($results | Where-Object { $_.ImageName -eq 'net.exe' -and $_.ParentImageName -eq 'powershell.exe' }).Count -ne 1) {
    throw 'Falta el candidato net.exe con padre powershell.exe.'
}

# Casos sinteticos independientes de la muestra OTRF.
$fixtures = @(
    [pscustomobject]@{Channel='Microsoft-Windows-Sysmon/Operational'; EventID='1'; ImageName='net.exe'; ParentImageName='pwsh.exe'},
    [pscustomobject]@{Channel='Microsoft-Windows-Sysmon/Operational'; EventID='1'; ImageName='net1.exe'; ParentImageName='net.exe'},
    [pscustomobject]@{Channel='Microsoft-Windows-Sysmon/Operational'; EventID='1'; ImageName='net.exe'; ParentImageName='cmd.exe'},
    [pscustomobject]@{Channel='Microsoft-Windows-Sysmon/Operational'; EventID='3'; ImageName='net.exe'; ParentImageName='powershell.exe'},
    [pscustomobject]@{Channel='Security'; EventID='1'; ImageName='net.exe'; ParentImageName='powershell.exe'},
    [pscustomobject]@{Channel='Microsoft-Windows-Sysmon/Operational'; EventID='1'; ImageName='whoami.exe'; ParentImageName='powershell.exe'}
)
$synthetic = @(Get-HuntCandidate -Events $fixtures)
if ($synthetic.Count -ne 2) { throw 'Fallo la prueba con controles sinteticos.' }
Write-Output 'OK: muestra OTRF y controles sinteticos.'
