![Threat Hunting](cabecera.svg)

[![Pruebas automáticas](https://github.com/Carlos-Martinez-marin/threat-hunting-portfolio/actions/workflows/tests.yml/badge.svg)](https://github.com/Carlos-Martinez-marin/threat-hunting-portfolio/actions/workflows/tests.yml)

# Threat Hunting Portfolio

Dos investigaciones reproducibles para aprender análisis defensivo. Incluyen hipótesis, consultas, pruebas y límites de la evidencia. Se han preparado con asistencia de IA y revisión mediante pruebas locales. No representan incidentes de clientes ni experiencia profesional acreditada.

| Caso | Datos | Resultado |
|---|---|---|
| [01 · Procesos Windows](01-procesos-windows/README.md) | Metadatos reducidos de una simulación pública de OTRF | Dos candidatos de creación de procesos entre 884 eventos. El extracto no permite confirmar intención ni identidad del proceso padre. |
| [02 · Accesos remotos](02-accesos-remotos/README.md) | Eventos sintéticos de inicio de sesión | Dos secuencias candidatas. Una tiene una explicación administrativa definida en el escenario. |

## Inicio rápido

Para el primer caso, usa PowerShell 7 y sigue las instrucciones de su README. Para el segundo, desde la raíz del repositorio ejecuta

~~~sh
python 02-accesos-remotos/hunt.py
python -m unittest discover -s 02-accesos-remotos -p "test_*.py"
~~~

Los scripts solo leen archivos locales. No necesitan acceso a sistemas corporativos.

## Alcance

Las consultas KQL son propuestas para adaptar al entorno correspondiente. Se han revisado contra la documentación de campos, pero no se han ejecutado en Microsoft Defender o Sentinel. Las pruebas locales validan la lógica de los scripts con los datos incluidos. No miden la eficacia en una red empresarial.

Cada informe distingue observaciones, hipótesis y datos pendientes. La procedencia y licencia de los datos públicos figuran en el caso 01. Los datos del caso 02 son ficticios.
