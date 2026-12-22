"""Modelo de referencia de la lógica del laboratorio. No interpreta KQL."""
import csv
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def leer(nombre):
    with (ROOT / "datos" / nombre).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def instante(valor):
    return datetime.fromisoformat(valor.replace("Z", "+00:00"))

def candidatos(procesos, red):
    salida = []
    for n in red:
        if n["ActionType"] != "ConnectionSuccess" or n["RemotePort"] != "443":
            continue
        if not n["DeviceId"] or not n["InitiatingProcessUniqueId"]:
            continue
        for p in procesos:
            if p["ActionType"] != "ProcessCreated":
                continue
            if p["FileName"].lower() not in ("powershell.exe", "pwsh.exe"):
                continue
            if p["DeviceId"] != n["DeviceId"] or not p["ProcessUniqueId"]:
                continue
            if p["ProcessUniqueId"] != n["InitiatingProcessUniqueId"]:
                continue
            if not p["ProcessCreationTime"] or instante(n["Timestamp"]) < instante(p["ProcessCreationTime"]):
                continue
            salida.append(n["EventKey"])
    return sorted(salida, key=lambda x: int(x[1:]))

if __name__ == "__main__":
    print("Eventos candidatos:", ", ".join(candidatos(leer("procesos.csv"), leer("red.csv"))))
