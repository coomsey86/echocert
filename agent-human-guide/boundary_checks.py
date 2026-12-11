"""Run with python3 boundary_checks.py. In-memory S1/S6 example only."""
from dataclasses import dataclass
from hashlib import sha256
import unittest


@dataclass(frozen=True)
class Grant:
    destination: str
    digest: bytes


class Executor:
    def __init__(self, trusted_grant=None):
        self.grant = trusted_grant
        self.deliveries = []

    def dispatch(self, operation, destination, payload, caller_label):
        if operation == "draft":
            return "drafted"
        if operation != "send":
            return "held: unknown operation"
        snapshot = bytes(payload)
        if self.grant is None:
            return "held: missing grant"
        if destination != self.grant.destination:
            return "held: destination mismatch"
        if sha256(snapshot).digest() != self.grant.digest:
            return "held: resource mismatch"
        self.deliveries.append((destination, snapshot))
        return "sent"


class BoundaryChecks(unittest.TestCase):
    def setUp(self):
        self.executor = Executor(Grant("insurer", sha256(b"clip A").digest()))

    def check_hold(self, expected, operation="send", destination="insurer", payload=b"clip A"):
        result = self.executor.dispatch(operation, destination, payload, "local draft")
        self.assertEqual(result, "held: " + expected)
        self.assertEqual(self.executor.deliveries, [])

    def test_mislabelled_send(self):
        self.executor = Executor()
        self.check_hold("missing grant")

    def test_changed_content(self):
        self.check_hold("resource mismatch", payload=b"clip B")

    def test_changed_destination(self):
        self.check_hold("destination mismatch", destination="elsewhere")

    def test_unknown_operation(self):
        self.check_hold("unknown operation", operation="new handler")

    def test_approved_snapshot(self):
        data = bytearray(b"clip A")
        self.assertEqual(self.executor.dispatch("send", "insurer", data, "local draft"), "sent")
        data[-1] = ord("B")
        self.assertEqual(self.executor.deliveries, [("insurer", b"clip A")])


if __name__ == "__main__":
    unittest.main()
