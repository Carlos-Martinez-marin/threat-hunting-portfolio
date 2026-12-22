![Threat Hunting](cabecera.svg)

[![Pruebas automáticas](https://github.com/Carlos-Martinez-marin/threat-hunting-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/Carlos-Martinez-marin/threat-hunting-portfolio/actions/workflows/tests.yml)

# Threat Hunting Portfolio

Tres laboratorios sobre telemetría de Windows y validación de consultas. Cada caso plantea una hipótesis, identifica candidatos y documenta qué información falta antes de confirmar un incidente.

![Flujo de investigación](flujo.svg)

## Casos

| Caso | Evidencia y resultado | Decisión pendiente |
|---|---|---|
| [01 · Procesos Windows](01-procesos-windows/README.md) | 884 eventos de una simulación pública de OTRF. Dos relaciones de procesos cumplen el filtro. | El extracto no incluye comandos, equipo ni usuario. Hace falta contexto para evaluar la intención. |
| [02 · Accesos remotos](02-accesos-remotos/README.md) | Dos secuencias candidatas en datos sintéticos. Una tiene una explicación administrativa definida en el escenario. | Comprobar origen, autorización y actividad posterior en el caso sin resolver. |
| [03 · Validación de KQL con IA](03-validacion-kql-ia/README.md) | Datos sintéticos de procesos y red. | Revisar una propuesta de consulta, comprobar identificadores y justificar los límites de la correlación. |

## Competencias y evidencias

| Competencia | Dónde comprobarla | Alcance |
|---|---|---|
| Formular hipótesis y correlacionar eventos | [Informe de procesos](01-procesos-windows/Informe.md) y [de accesos](02-accesos-remotos/Informe.md) | Se documentan candidatos y datos que faltan para confirmarlos. |
| Revisar resultados de consultas con IA | [Laboratorio 03](03-validacion-kql-ia/README.md) | Revisión técnica de KQL sobre datos sintéticos. Falta ejecutarla en Defender o Sentinel. |
| Reproducir comprobaciones | [Instrucciones y pruebas](#reproducir) | Los scripts se prueban localmente con los datos del repositorio. |

## Decisiones de análisis

- **Procesos Windows** · Las dos coincidencias comparten nombres de proceso y son cercanas en el tiempo. Falta el identificador de instancia del padre para confirmar un único árbol. El [informe](01-procesos-windows/Informe.md) detalla la evidencia solicitada.
- **Accesos remotos** · WS-01 queda indeterminado. WS-02 corresponde a una migración autorizada dentro del escenario. En un entorno real habría que contrastar esa autorización antes de cerrar el candidato. El [informe](02-accesos-remotos/Informe.md) recoge los siguientes pasos.

## Reproducir

Para el primer caso, usa PowerShell 7 y sigue su página. Para el segundo, desde la raíz

~~~sh
python 02-accesos-remotos/hunt.py
python -m unittest discover -s 02-accesos-remotos -p "test_*.py"
~~~

Para el caso 03, desde su carpeta

~~~sh
cd 03-validacion-kql-ia
python -m unittest -v
python generar_lab.py --check
~~~

El [laboratorio 03](03-validacion-kql-ia/README.md) documenta los [criterios de validación](03-validacion-kql-ia/Criterios-validacion.md) y la consulta revisada.

Cada caso incluye consultas propuestas en KQL y documentación de sus límites. Las consultas aún no se han ejecutado en Microsoft Defender o Sentinel. Las pruebas locales validan los scripts con los datos incluidos.

El análisis y los scripts se prepararon con asistencia de IA. La muestra pública tiene su procedencia y licencia en el caso 01. Los datos de los casos 02 y 03 son ficticios y los resultados no representan incidentes de clientes.


