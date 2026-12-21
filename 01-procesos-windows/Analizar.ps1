param([string]$CsvPath = (Join-Path $PSScriptRoot 'datos\otrf_metadatos.csv'))

$ErrorActionPreference = 'Stop'
. (Join-Path $PSScriptRoot 'Hunt.ps1')
$events = @(Import-Csv -LiteralPath $CsvPath -Encoding UTF8)
$candidates = @(Get-HuntCandidate -Events $events | Sort-Object Timestamp)
Write-Output ("Registros leidos: {0}" -f $events.Count)
Write-Output ("Candidatos: {0}" -f $candidates.Count)
$candidates | Format-Table -AutoSize
