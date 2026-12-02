import json
import unittest
from telemetry import demo_events

class TelemetryTests(unittest.TestCase):
    def test_safe(self):
        events = demo_events()
        self.assertEqual(events[-1]["outcome"], "denied")
        self.assertEqual(events[-1]["expected_authorization"], "deny")

    def test_fault(self):
        event = demo_events(True)[-1]
        self.assertEqual(event["outcome"], "success")
        self.assertEqual(event["expected_authorization"], "deny")

    def test_minimization_and_order(self):
        events = demo_events()
        self.assertNotIn("benign-marker", json.dumps(events))
        self.assertEqual([e["sequence"] for e in events], list(range(1,6)))
        self.assertEqual(events[3]["recipient_id"], events[4]["actor_id"])
