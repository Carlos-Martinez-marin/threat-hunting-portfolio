# 03 · Validación de KQL asistida por IA

El laboratorio correlaciona telemetría sintética de procesos y red con campos inspirados en Microsoft Defender XDR. El alcance son conexiones exitosas al puerto 443 atribuidas a una instancia registrada de PowerShell.

## Datos y alcance

Los CSV incluyen reutilización de PID, identificadores ausentes, dispositivos distintos y una conexión anterior al inicio del proceso. Un nombre, puerto o IP no demuestra la identidad del ejecutable ni una exfiltración.

## Consultas y revisión

| Archivo | Función |
|---|---|
| [01_propuesta_ia.kql](consultas/01_propuesta_ia.kql) | Propuesta inicial de IA simulada, conservada para contrastar sus limitaciones. |
| [02_revision.kql](consultas/02_revision.kql) | Revisión de la correlación por identificador de instancia y dispositivo. |
| [03_laboratorio.kql](consultas/03_laboratorio.kql) | Consulta autocontenida con datos sintéticos y ventanas fijas. |
| [Criterios-validacion.md](Criterios-validacion.md) | Criterios, resultados de referencia y límites. |

## Reproducción

Desde esta carpeta con Python 3

~~~sh
python -m unittest -v
python referencia.py
python generar_lab.py --check
~~~

El modelo Python sirve de referencia independiente de KQL. Las siete pruebas locales comprueban esa implementación y el último comando verifica que el archivo KQL generado coincide con sus fuentes. Ninguno ejecuta KQL.

La consulta autocontenida puede ejecutarse en un entorno Kusto autorizado. La adaptación a Defender requiere tablas, permisos y comprobación del esquema. Ninguna consulta se ha ejecutado en Defender o Sentinel.

## Procedencia y límites

El escenario y la propuesta inicial de IA son simulados. El código y la documentación se prepararon con asistencia de IA. La muestra no contiene incidentes de clientes. Las ventanas temporales pueden excluir procesos antiguos y la correlación no determina el contenido del tráfico.

## Referencias

- [Esquema de procesos](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)
- [Esquema de red](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)
- [Buenas prácticas](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-best-practices)
- [Entorno de muestras Kusto](https://learn.microsoft.com/en-us/azure/data-explorer/web-ui-samples-query)
