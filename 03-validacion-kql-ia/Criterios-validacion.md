# Criterios de validación de la consulta

## Alcance

El escenario utiliza telemetría sintética de procesos y red. La propuesta inicial de IA es simulada y se conserva en [01_propuesta_ia.kql](consultas/01_propuesta_ia.kql). La consulta revisada está en [02_revision.kql](consultas/02_revision.kql).

## Revisión técnica

- La propuesta inicial correlaciona por dispositivo y PID. La reutilización de PID puede asociar una conexión a otra instancia.
- La revisión exige identificadores de instancia presentes y coincidentes en el mismo dispositivo. También comprueba que la conexión no preceda al inicio del proceso.
- Los registros sin identificador o sin proceso correspondiente quedan sin atribuir. Los filtros se limitan a conexiones exitosas al puerto 443 y a nombres de PowerShell.
- La correlación identifica una instancia registrada. No demuestra el contenido del tráfico, la identidad del ejecutable ni una exfiltración.

## Comprobaciones reproducibles

La implementación Python de referencia procesa los CSV incluidos. Sus siete pruebas cubren reutilización de PID, dispositivo distinto, identificadores ausentes, orden temporal y filtros de proceso, puerto y acción. En la muestra devuelve N1, N2 y N3.

~~~sh
python -m unittest -v
python referencia.py
python generar_lab.py --check
~~~

Estas comprobaciones validan Python y la generación del archivo KQL. La consulta KQL sigue pendiente de ejecución en Defender o en un entorno Kusto autorizado. Los esquemas y permisos deben verificarse allí.
