"""Genera un KQL autocontenido a partir de los CSV y la consulta de referencia."""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
P_FIELDS = [("Timestamp", "datetime"), ("DeviceId", "string"), ("DeviceName", "string"),
            ("FileName", "string"), ("ProcessId", "long"), ("ProcessUniqueId", "string"),
            ("ProcessCreationTime", "datetime"), ("ActionType", "string")]
N_FIELDS = [("EventKey", "string"), ("Timestamp", "datetime"), ("DeviceId", "string"),
            ("DeviceName", "string"), ("InitiatingProcessId", "long"),
            ("InitiatingProcessUniqueId", "string"), ("RemoteIP", "string"),
            ("RemotePort", "long"), ("ActionType", "string")]

def tabla(nombre, archivo, campos):
    with (ROOT / "datos" / archivo).open(encoding="utf-8", newline="") as f:
        filas = list(csv.DictReader(f))
    valores = []
    for fila in filas:
        celdas = []
        for campo, tipo in campos:
            v = fila[campo]
            if tipo == "datetime":
                celdas.append("datetime(" + v + ")" if v else "datetime(null)")
            elif tipo == "long":
                celdas.append(str(int(v)) if v else "long(null)")
            else:
                celdas.append(json.dumps(v, ensure_ascii=False))
        valores.append("    " + ", ".join(celdas))
    esquema = ", ".join(campo + ":" + tipo for campo, tipo in campos)
    return "let " + nombre + " = datatable(" + esquema + ")[\n" + ",\n".join(valores) + "\n];\n"

def generar():
    q = (ROOT / "consultas" / "02_revision.kql").read_text(encoding="utf-8")
    cambios = {
        "ago(1d)": "datetime(2026-12-19T00:00:00Z)",
        "ago(2d)": "datetime(2026-12-18T00:00:00Z)",
        "= DeviceProcessEvents": "= SampleProcesses",
        "= DeviceNetworkEvents": "= SampleNetwork",
        "| project NetworkTime=Timestamp": "| project EventKey, NetworkTime=Timestamp",
        "| project NetworkTime, DeviceId": "| project EventKey, NetworkTime, DeviceId",
    }
    for antes, despues in cambios.items():
        if q.count(antes) != 1:
            raise ValueError("Cambio inesperado en la consulta: " + antes)
        q = q.replace(antes, despues)
    return ("// Datos sintéticos. Ventana fija para que el ejemplo sea reproducible.\n"
            + tabla("SampleProcesses", "procesos.csv", P_FIELDS)
            + tabla("SampleNetwork", "red.csv", N_FIELDS) + q)

if __name__ == "__main__":
    destino = ROOT / "consultas" / "03_laboratorio.kql"
    texto = generar()
    if "--check" in sys.argv:
        if not destino.exists() or destino.read_text(encoding="utf-8") != texto:
            raise SystemExit("El laboratorio generado no coincide.")
        print("Laboratorio KQL generado correctamente.")
    else:
        destino.write_text(texto, encoding="utf-8")
        print("Archivo generado:", destino.name)
