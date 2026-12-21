"""Correlación defensiva de accesos remotos fallidos y correctos."""

import argparse
import csv
import ipaddress
import json
from collections import defaultdict, deque
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path


@dataclass(frozen=True)
class Event:
    time: datetime
    computer: str
    account: str
    source_ip: str
    event_id: int
    logon_type: int
    record_id: int


def parse_time(value):
    value = value.strip()
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("La fecha debe incluir zona horaria")
    return parsed.astimezone(timezone.utc)


def load_events(path):
    required = {"time_utc", "computer", "account", "source_ip", "event_id", "logon_type", "record_id"}
    records = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Faltan columnas requeridas")
        for line, row in enumerate(reader, 2):
            try:
                event = Event(
                    parse_time(row["time_utc"]),
                    row["computer"].strip().casefold(),
                    row["account"].strip().casefold(),
                    row["source_ip"].strip(),
                    int(row["event_id"]),
                    int(row["logon_type"]),
                    int(row["record_id"]),
                )
                if not event.computer or event.record_id < 1:
                    raise ValueError("Equipo o identificador inválido")
                key = (event.computer, event.record_id)
                if key in records and records[key] != event:
                    raise ValueError("Identificador duplicado con datos distintos")
                records[key] = event
            except (ValueError, TypeError, AttributeError) as error:
                raise ValueError(f"Fila {line}: {error}") from error
    return sorted(records.values(), key=lambda event: (event.time, event.computer, event.record_id))


def correlation_key(event):
    if not event.computer or not event.account or event.account == "-":
        return None
    try:
        address = ipaddress.ip_address(event.source_ip)
    except ValueError:
        return None
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped:
        address = address.ipv4_mapped
    return event.computer, event.account, str(address)


def find_candidates(events, threshold=3, window_minutes=10):
    if threshold < 1 or window_minutes < 1:
        raise ValueError("El umbral y la ventana deben ser positivos")
    window = timedelta(minutes=window_minutes)
    failures = defaultdict(deque)
    candidates = []
    for event in sorted(events, key=lambda e: (e.time, e.computer, e.record_id)):
        if event.event_id not in (4624, 4625) or event.logon_type != 10:
            continue
        key = correlation_key(event)
        if key is None:
            continue
        queue = failures[key]
        cutoff = event.time - window
        while queue and queue[0].time < cutoff:
            queue.popleft()
        if event.event_id == 4625:
            queue.append(event)
            continue
        previous = [failure for failure in queue if failure.time < event.time]
        if len(previous) >= threshold:
            candidates.append({
                "computer": key[0],
                "account": key[1],
                "source_ip": key[2],
                "success_record_id": event.record_id,
                "success_time": event.time.isoformat(),
                "failure_count": len(previous),
                "failure_record_ids": [failure.record_id for failure in previous],
            })
    return candidates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=Path(__file__).with_name("eventos.csv"))
    parser.add_argument("--threshold", type=int, default=3)
    parser.add_argument("--window-minutes", type=int, default=10)
    args = parser.parse_args()
    try:
        events = load_events(args.csv)
        candidates = find_candidates(events, args.threshold, args.window_minutes)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"unique_events": len(events), "candidates": candidates}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
