function Get-HuntCandidate {
    param([Parameter(Mandatory = $true)][object[]]$Events)

    foreach ($event in $Events) {
        if ($event.Channel -ne 'Microsoft-Windows-Sysmon/Operational' -or $event.EventID -ne '1') {
            continue
        }
        $isCandidate = ($event.ImageName -eq 'net.exe' -and $event.ParentImageName -in @('powershell.exe', 'pwsh.exe')) -or
                   ($event.ImageName -eq 'net1.exe' -and $event.ParentImageName -eq 'net.exe')
        if ($isCandidate) {
            $event | Select-Object Timestamp, ImageName, ParentImageName, ProcessGuid, ParentProcessId
        }
    }
}
