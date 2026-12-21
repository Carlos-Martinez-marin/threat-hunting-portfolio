# Investigación de procesos en Windows

Caso formativo de threat hunting sobre telemetría de un laboratorio público de OTRF. Proyecto asistido con IA. Los resultados son candidatos para revisión y no demuestran por sí solos un incidente.

## Pregunta

¿Aparecen procesos `net.exe` iniciados por PowerShell o `net1.exe` iniciados por `net.exe` en los eventos de creación de procesos disponibles?

La hipótesis es que esas relaciones pueden merecer revisión. La consulta no demuestra qué argumentos se usaron ni si la actividad fue maliciosa.

## Reproducir el análisis

En Windows, abre PowerShell en esta carpeta. Los scripts solo leen el CSV incluido y muestran resultados.

```powershell
.\Analizar.ps1
.\Probar.ps1
```

Se esperan 884 registros de entrada y 2 candidatos. Las pruebas incluyen controles sintéticos separados de la muestra de OTRF. Si la política de ejecución bloquea scripts, consulta con el administrador de tu equipo y no cambies políticas de seguridad para esta práctica.

Para practicar la lectura de datos con comandos interactivos, desde esta carpeta también puedes usar

```powershell
$datos = Import-Csv -LiteralPath .\datos\otrf_metadatos.csv -Encoding UTF8
$datos.Count
$datos | Where-Object {
    $_.Channel -eq 'Microsoft-Windows-Sysmon/Operational' -and $_.EventID -eq '1' -and (
        ($_.ImageName -eq 'net.exe' -and $_.ParentImageName -in @('powershell.exe','pwsh.exe')) -or
        ($_.ImageName -eq 'net1.exe' -and $_.ParentImageName -eq 'net.exe')
    )
} | Select-Object Timestamp, ImageName, ParentImageName
```

Los scripts se comprobaron con PowerShell 7. La política del entorno de prueba bloqueó su ejecución mediante Windows PowerShell 5.1. Los comandos interactivos anteriores también se comprobaron con Windows PowerShell.

## Archivos

| Archivo | Función |
|---|---|
| `datos/otrf_metadatos.csv` | Extracto reducido del laboratorio público |
| `Hunt.ps1` | Filtro de eventos de creación de procesos |
| `Analizar.ps1` | Ejecución local del filtro |
| `Probar.ps1` | Comprobaciones de muestra y controles sintéticos |
| `Defender.kql` | Propuesta equivalente en Defender XDR, pendiente de ejecutar allí |
| `Informe.md` | Evidencias, límites y siguientes pasos |
| `Ejercicio.md` | Preguntas para practicar antes de leer el informe |
| `datos/LICENCIA_OTRF.txt` | Licencia del proyecto de origen |

## Alcance y procedencia

El CSV procede del extracto de metadatos del laboratorio de [OTRF Security-Datasets](https://github.com/OTRF/Security-Datasets/blob/master/datasets/atomic/windows/discovery/host/empire_shell_net_localgroup_administrators.zip). Se han limitado los campos y nombres de ejecutables. `Timestamp` procede de `@timestamp` y puede diferir de `UtcTime` de Sysmon. El extracto carece de línea de comandos, equipo y usuario. No contiene los registros originales completos. Huella SHA-256 del CSV incluido `0e82f45baf11ff1f53921e983c17b5fa16580889528d10dfb904331287cd7537`.

El proyecto utiliza una muestra de laboratorio, no datos de clientes. Consulta la licencia incluida y las fuentes de `Informe.md`. La propuesta KQL utiliza otro esquema y no se ha probado en una consola Defender.

## Para presentarlo

Ejecuta los scripts, revisa el informe y explica qué observas, qué falta y cómo comprobarías una explicación legítima. Personaliza el informe con tus propias conclusiones y señala la ayuda de IA utilizada antes de incorporarlo a tu portfolio.
