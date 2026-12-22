# Caso 02 · Accesos remotos

## Hipótesis

Una secuencia de tres o más fallos y un inicio correcto de tipo 10, para la misma cuenta, equipo y dirección de origen en diez minutos, merece revisión. El umbral se fijó para el escenario y requiere ajuste según el entorno. Una coincidencia no demuestra una cuenta comprometida.

## Datos y alcance

El CSV es completamente sintético. Se inspira en los eventos de seguridad de Windows 4625 y 4624. El tipo 10 corresponde a RemoteInteractive. La cuenta incluye el dominio. Las direcciones pertenecen a rangos reservados para documentación.

El programa espera una fila normalizada por evento, fecha con zona horaria e identificador de registro único por equipo dentro de un único registro Security. Los duplicados idénticos se eliminan y los conflictivos provocan un error. En datos reales habría que identificar también el origen y los reinicios o rotaciones del registro.

## Reproducir

Requiere Python 3.9 o posterior y ninguna dependencia externa. Desde la raíz del repositorio ejecuta

```sh
python 02-accesos-remotos/hunt.py
python -m unittest discover -s 02-accesos-remotos -p "test_*.py"
```

Puedes ajustar los parámetros con `--threshold` y `--window-minutes`. La ventana incluye su límite inferior y excluye fallos con la misma marca temporal que el éxito. El orden de llegada de las filas no afecta al resultado.

## Resultados del escenario

| Éxito | Evidencia previa | Interpretación |
|---|---|---|
| 104 en WS-01 | Fallos 101, 102 y 103 | Candidato sin contexto suficiente. Consultar autorización, origen y actividad posterior. |
| 204 en WS-02 | Fallos 201, 202 y 203 | Candidato explicado en el escenario por una migración autorizada. En producción habría que comprobar esa autorización. |

El resto incluye menos fallos, fuera de ventana, de otro tipo de acceso, de otra combinación de equipo y origen o sin IP. Las pruebas cubren también duplicados, orden temporal y direcciones IPv4 representadas como IPv6.

El informe con la decisión y los pasos de revisión está en [Informe.md](Informe.md).

## Adaptación a Sentinel

`Sentinel.kql` propone una consulta sobre `SecurityEvent`. Requiere comprobar los campos del conector y ejecutarla en un entorno autorizado. La consulta aún no se ha ejecutado en Sentinel. Usa comparación textual de IP, mientras que Python normaliza las direcciones. También limita el análisis a un día de éxitos.

## Límites

Este filtro no cubre intentos distribuidos entre IP, cuentas o equipos. Una dirección puede corresponder a una VPN o a un intermediario. La ausencia de coincidencias tampoco descarta un incidente. Antes de usar una alerta real, revisa la cobertura de auditoría, la sincronización horaria, los motivos de fallo y la actividad de la sesión.

## Referencias

- [Microsoft · Evento 4624](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4624)
- [Microsoft · Evento 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625)
- [Microsoft · Esquema SecurityEvent](https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/securityevent)
- [RFC 5737 · Rangos IPv4 de documentación](https://www.rfc-editor.org/rfc/rfc5737)

