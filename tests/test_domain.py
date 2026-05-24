import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "services" / "api"))
import core

class DomainTests(unittest.TestCase):
    def test_conflicting_inputs_reduce_fusion_confidence(self):
        same = core.fuse_observations([{"label": "aerial_object", "confidence": 0.8}, {"label": "aerial_object", "confidence": 0.8}])
        mixed = core.fuse_observations([{"label": "aerial_object", "confidence": 0.8}, {"label": "bird", "confidence": 0.8}])
        self.assertLess(mixed["confidence"], same["confidence"])

    def test_authorized_remote_id_is_non_threat(self):
        fused = core.fuse_observations(core.SEED["observations"], "AUTH-DRONE-001")
        self.assertEqual(fused["track_class"], "authorized_non_threat")

    def test_alert_acknowledgement_is_simulated(self):
        self.assertEqual(core.acknowledge_alert("alert-1", "analyst")["status"], "acknowledged-simulated")

if __name__ == "__main__":
    unittest.main()
