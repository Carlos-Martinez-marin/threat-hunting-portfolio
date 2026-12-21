import csv
import tempfile
import unittest
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

from hunt import Event, find_candidates, load_events, parse_time


START = parse_time("2026-01-15T09:00:00Z")


def event(minutes, record_id, event_id=4625, **changes):
    base = Event(START + timedelta(minutes=minutes), "ws-01", "lab\\ana", "192.0.2.10", event_id, 10, record_id)
    return replace(base, **changes)


class HuntTests(unittest.TestCase):
    def test_sample(self):
        events = load_events(Path(__file__).with_name("eventos.csv"))
        results = find_candidates(events)
        self.assertEqual(len(events), 25)
        self.assertEqual([r["success_record_id"] for r in results], [104, 204])
        self.assertEqual(results[0]["failure_record_ids"], [101, 102, 103])

    def test_boundary_included(self):
        events = [event(0, 1), event(1, 2), event(2, 3), event(10, 4, 4624)]
        self.assertEqual(len(find_candidates(events)), 1)

    def test_outside_window(self):
        events = [event(0, 1), event(1, 2), event(2, 3), event(10.01, 4, 4624)]
        self.assertEqual(find_candidates(events), [])

    def test_other_keys_do_not_join(self):
        for change in ({"computer": "ws-02"}, {"account": "lab\\other"}, {"source_ip": "192.0.2.11"}):
            with self.subTest(change=change):
                events = [event(0, 1), event(1, 2), event(2, 3, **change), event(3, 4, 4624)]
                self.assertEqual(find_candidates(events), [])

    def test_future_and_simultaneous_failures_excluded(self):
        events = [event(0, 1), event(1, 2), event(2, 3, 4624), event(2, 4), event(3, 5)]
        self.assertEqual(find_candidates(events), [])

    def test_missing_ip_and_wrong_logon_type(self):
        events = [event(0, 1, source_ip="-"), event(1, 2, logon_type=2), event(2, 3), event(3, 4, 4624)]
        self.assertEqual(find_candidates(events), [])

    def test_ipv4_mapped_ipv6(self):
        events = [event(0, 1), event(1, 2, source_ip="::ffff:192.0.2.10"), event(2, 3), event(3, 4, 4624)]
        self.assertEqual(len(find_candidates(events)), 1)

    def test_unsorted_input(self):
        events = [event(3, 4, 4624), event(2, 3), event(1, 2), event(0, 1)]
        self.assertEqual(find_candidates(events)[0]["failure_record_ids"], [1, 2, 3])

    def test_parameter_validation(self):
        with self.assertRaises(ValueError):
            find_candidates([], threshold=0)
        with self.assertRaises(ValueError):
            find_candidates([], window_minutes=0)

    def test_timezone_required(self):
        with self.assertRaises(ValueError):
            parse_time("2026-01-15T09:00:00")
        self.assertEqual(parse_time("2026-01-15T10:00:00+01:00"), START)

    def test_duplicate_records(self):
        fields = ["time_utc", "computer", "account", "source_ip", "event_id", "logon_type", "record_id"]
        row = dict(zip(fields, ["2026-01-15T09:00:00Z", "WS-01", "LAB\\ana", "192.0.2.10", "4625", "10", "1"]))
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "events.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows([row, row])
            self.assertEqual(len(load_events(path)), 1)
            with path.open("a", newline="", encoding="utf-8") as stream:
                csv.DictWriter(stream, fieldnames=fields).writerow({**row, "event_id": "4624"})
            with self.assertRaises(ValueError):
                load_events(path)


if __name__ == "__main__":
    unittest.main()
