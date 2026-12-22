# 03 · Validar una consulta KQL asistida por IA

Laboratorio educativo con telemetría **sintética** que imita campos de Microsoft Defender. La pregunta es qué conexiones registradas como exitosas en el puerto 443 se pueden atribuir a una instancia concreta de PowerShell.

El caso incluye reutilización de PID, campos vacíos, un proceso en otro dispositivo y un evento anterior al inicio del proceso. Una coincidencia de nombre, puerto o IP no demuestra exfiltración ni intención maliciosa.

El filtro por nombre localiza candidatos. Para verificar la identidad del ejecutable harían falta datos adicionales, como ruta y firma.

## Cómo practicar

1. Lee [Ejercicio.md](Ejercicio.md) y revisa la propuesta de la IA antes de consultar la revisión.
2. Inspecciona los dos CSV de datos y explica qué eventos deberían coincidir.
3. Ejecuta las pruebas desde esta carpeta con Python 3.

~~~sh
python -m unittest -v
python referencia.py
python generar_lab.py --check
~~~

4. Compara tu razonamiento con [consultas/02_revision.kql](consultas/02_revision.kql) y el laboratorio autocontenido [consultas/03_laboratorio.kql](consultas/03_laboratorio.kql). Para ejecutar KQL puedes usar un entorno Kusto autorizado, como el clúster público de muestras de Azure Data Explorer. Microsoft exige iniciar sesión y no exige una suscripción de Azure para ese clúster.
5. Registra qué cambiaste, qué resultados esperabas y qué límites quedan.

## Alcance de las pruebas

Las pruebas de Python comprueban una implementación de referencia y la generación del archivo de muestra. **No ejecutan KQL ni sustituyen las pruebas en Defender**. La consulta de Defender requiere tablas, permisos y telemetría reales. Las ventanas temporales pueden dejar fuera procesos antiguos. Comprueba los campos y tipos en el esquema de tu entorno.

La referencia de Python usa todos los registros de la muestra. Todos están dentro de las ventanas fijas del laboratorio.

El ejercicio y el código se prepararon con asistencia de IA. Los datos no proceden de una organización ni representan incidentes reales. Falta la resolución individual del alumno.

## Referencias

- [Esquema de procesos](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-deviceprocessevents-table)
- [Esquema de red](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table)
- [Identificadores y buenas prácticas](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-best-practices)
- [Entorno gratuito de muestras Kusto](https://learn.microsoft.com/en-us/azure/data-explorer/web-ui-samples-query)
- [Límites de ConnectionSuccess](https://learn.microsoft.com/en-us/defender-endpoint/network-protection)
