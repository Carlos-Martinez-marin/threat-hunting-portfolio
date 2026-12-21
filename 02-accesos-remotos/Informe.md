# Informe · Correlación de accesos remotos

## Alcance

Análisis de 25 eventos sintéticos normalizados. La pregunta es si una misma cuenta registra al menos tres fallos antes de un acceso correcto, en el mismo equipo y desde la misma IP, durante los diez minutos anteriores. Se limita al tipo de inicio de sesión 10.

## Hallazgos

1. En WS-01, los registros 101, 102 y 103 preceden al 104. La secuencia cumple los criterios. El origen y la autorización no están verificados.
2. En WS-02, los registros 201, 202 y 203 preceden al 204. El escenario define una migración autorizada. Un analista necesitaría comprobar el cambio y su responsable con una fuente independiente.

La regla devuelve dos candidatos. El primero queda indeterminado. El segundo ilustra un falso positivo respecto a la hipótesis de actividad no autorizada, bajo el contexto definido para el ejercicio.

## Decisión y seguimiento

Revisar el motivo de los fallos, el origen de la conexión, los cambios autorizados y la actividad de la sesión. Si el propietario desconoce el acceso o aparecen acciones no autorizadas, escalar según el procedimiento del equipo. No se propone bloquear una cuenta a partir de este recuento.

## Validación

Las pruebas unitarias comprueban el ejemplo, la ventana temporal, las claves de correlación, registros duplicados y casos incompletos. El programa normaliza las direcciones IP y ordena por fecha. Una misma serie de fallos puede generar varios candidatos si se producen varios éxitos dentro de la ventana.

No se han medido tasas de detección o falsos positivos en una red real. La consulta de Sentinel queda pendiente de ejecución y ajuste al conector.
