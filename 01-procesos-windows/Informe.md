# Informe de investigación

## Hipótesis y alcance

Se buscan creaciones de `net.exe` con PowerShell como padre registrado y de `net1.exe` con `net.exe` como padre registrado. El filtro cubre relaciones de nombres de proceso en la muestra, sin acreditar que ambas observaciones pertenezcan a una única instancia de árbol de procesos.

## Observaciones

El filtro sobre los 884 registros devuelve dos candidatos del canal Sysmon, evento 1.

| Timestamp UTC del extracto | Proceso | Padre registrado |
|---|---|---|
| 2020-09-21 23:18:52.372 | net.exe | powershell.exe |
| 2020-09-21 23:18:52.389 | net1.exe | net.exe |

Los eventos son cercanos en el tiempo. Los nombres de padre son compatibles con una secuencia, pero el extracto no incluye el identificador de instancia del proceso padre para verificarla. Dos registros coincidentes no equivalen a dos incidentes.

## Interpretación

La secuencia puede corresponder a una consulta administrativa legítima. También podría ser parte de actividad de descubrimiento. El contexto publicado por OTRF describe una simulación de enumeración de grupos locales, asociable a [MITRE ATT&CK T1069.001](https://attack.mitre.org/techniques/T1069/001/). La línea de comandos no está en este extracto y el filtro por sí solo no confirma esa técnica.

## Datos que solicitaría

- Línea de comandos y árbol de procesos con identificadores de instancia.
- Equipo, cuenta, autorización y actividad previa y posterior.
- Contexto operativo para comprobar si había una tarea administrativa prevista.

## Límites y decisión

La evidencia reducida justifica revisar los candidatos y solicitar contexto. No permite confirmar una intrusión ni determinar la intención. El filtro también omite otros mecanismos de enumeración y puede generar falsos positivos en tareas legítimas. Se debe validar con muestras benignas representativas antes de proponer una alerta operativa.

## Fuentes

- [OTRF Security-Datasets, muestra de laboratorio](https://github.com/OTRF/Security-Datasets/blob/master/datasets/atomic/windows/discovery/host/empire_shell_net_localgroup_administrators.zip)
- [Microsoft, eventos Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Microsoft, esquema DeviceProcessEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)

## Preparación y validación

El informe y los scripts se prepararon con asistencia de IA. Las comprobaciones locales se reproducen con los comandos del README. La interpretación queda limitada a los campos del extracto.

