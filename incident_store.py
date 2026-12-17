# incident_store.py
# Closed-loop incident store: logs every detection, action, and outcome for retraining.

import json
import os
from datetime import datetime
from typing import Dict, List


class IncidentStore:
    def __init__(self, path: str = "data/incidents.jsonl"):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)

    def log(self, record: Dict) -> None:
        record["logged_at"] = datetime.utcnow().isoformat() + "Z"
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")

    def resolved_incidents(self) -> List[Dict]:
        """Return incidents marked resolved — used for monthly model retraining."""
        results = []
        if not os.path.exists(self.path):
            return results
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                rec = json.loads(line)
                if rec.get("resolved"):
                    results.append(rec)
        return results
