"""Domain logic for the Sarab runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "sarab",
  "title": "Sarab",
  "tagline": "Passive multi-sensor aerial-object detection research for civilian-site awareness.",
  "description": "Passive multi-sensor aerial-object detection and fusion research platform.",
  "commit": "feat: initialize Sarab passive detection research MVP",
  "ui": "dashboard",
  "banner": "PASSIVE SYNTHETIC DETECTION RESEARCH ONLY - NO COUNTERMEASURES",
  "domain": "passive synthetic multi-sensor aerial-object detection research",
  "endpoints": [
    "GET /v1/sensors",
    "POST /v1/observations/simulated",
    "POST /v1/scenarios/{name}/start",
    "GET /v1/tracks",
    "POST /v1/alerts/{id}/acknowledge",
    "GET /v1/model-cards"
  ],
  "tables": [
    "sensor_nodes",
    "observations",
    "classifications",
    "tracks",
    "track_updates",
    "authorized_assets",
    "simulated_alerts",
    "model_cards"
  ],
  "roadmap": [
    "Synthetic dataset generator",
    "acoustic benchmark",
    "visual-model adapter interface",
    "authorized asset registry",
    "model-card translation",
    "privacy review checklist"
  ]
}
''')
SEED = json.loads(r'''
{
  "facility": "Fictional Research Park",
  "sensors": [
    {
      "id": "rf-1",
      "type": "rf",
      "synthetic": true
    },
    {
      "id": "ac-1",
      "type": "acoustic",
      "synthetic": true
    },
    {
      "id": "op-1",
      "type": "optical",
      "synthetic": true
    }
  ],
  "observations": [
    {
      "sensor": "rf-1",
      "modality": "rf",
      "label": "rotorcraft_feature",
      "confidence": 0.74,
      "synthetic": true
    },
    {
      "sensor": "ac-1",
      "modality": "acoustic",
      "label": "bird",
      "confidence": 0.62,
      "synthetic": true
    },
    {
      "sensor": "op-1",
      "modality": "optical",
      "label": "aerial_object",
      "confidence": 0.68,
      "synthetic": true
    }
  ],
  "authorized_assets": [
    {
      "remote_id": "AUTH-DRONE-001",
      "purpose": "inspection"
    }
  ]
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


def classify_observation(observation):
    label = observation.get("label", "unknown")
    if label == "bird":
        return {"class": "non_drone", "confidence": observation["confidence"]}
    if label in {"rotorcraft_feature", "aerial_object"}:
        return {"class": "unclassified_aerial_object", "confidence": observation["confidence"]}
    return {"class": "unknown", "confidence": observation.get("confidence", 0.2)}


def fuse_observations(observations, authorized_remote_id=None):
    if authorized_remote_id:
        known = {asset["remote_id"] for asset in SEED["authorized_assets"]}
        if authorized_remote_id in known:
            return {"track_class": "authorized_non_threat", "confidence": 0.1, "requires_human_review": False}
    classes = [classify_observation(obs) for obs in observations]
    base = sum(item["confidence"] for item in classes) / len(classes)
    unique_classes = {item["class"] for item in classes}
    penalty = 0.25 if len(unique_classes) > 1 else 0
    confidence = max(0, round(base - penalty, 3))
    return {"track_class": "unclassified_aerial_object" if confidence >= 0.45 else "low_confidence_observation", "confidence": confidence, "requires_human_review": True}


def acknowledge_alert(alert_id, analyst):
    return {"alert_id": alert_id, "acknowledged_by": analyst, "status": "acknowledged-simulated"}


def run_demo(payload=None):
    return {"conflicting_track": fuse_observations(SEED["observations"]), "authorized_track": fuse_observations(SEED["observations"], "AUTH-DRONE-001"), "model_card": {"synthetic_data_only": True, "false_positive_risk": "documented"}}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
