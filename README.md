![Threat Hunting](cabecera.svg)

[![Pruebas automáticas](https://github.com/Carlos-Martinez-marin/threat-hunting-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/Carlos-Martinez-marin/threat-hunting-portfolio/actions/workflows/tests.yml)

# Threat Hunting Portfolio

Dos investigaciones sobre telemetría de Windows. Cada caso plantea una hipótesis, identifica candidatos y documenta qué información falta antes de confirmar un incidente.

![Flujo de investigación](flujo.svg)

## Casos

| Caso | Evidencia y resultado | Decisión pendiente |
|---|---|---|
| [01 · Procesos Windows](01-procesos-windows/README.md) | 884 eventos de una simulación pública de OTRF. Dos relaciones de procesos cumplen el filtro. | El extracto no incluye comandos, equipo ni usuario. Hace falta contexto para evaluar la intención. |
| [02 · Accesos remotos](02-accesos-remotos/README.md) | Dos secuencias candidatas en datos sintéticos. Una tiene una explicación administrativa definida en el escenario. | Comprobar origen, autorización y actividad posterior en el caso sin resolver. |

## Reproducir

Para el primer caso, usa PowerShell 7 y sigue su página. Para el segundo, desde la raíz

~~~sh
python 02-accesos-remotos/hunt.py
python -m unittest discover -s 02-accesos-remotos -p "test_*.py"
~~~

Cada caso incluye consultas propuestas en KQL y documentación de sus límites. Las consultas aún no se han ejecutado en Microsoft Defender o Sentinel. Las pruebas locales validan los scripts con los datos incluidos.

El análisis y los scripts se prepararon con asistencia de IA. La muestra pública tiene su procedencia y licencia en el caso 01. Los datos del caso 02 son ficticios y los resultados no representan incidentes de clientes.


