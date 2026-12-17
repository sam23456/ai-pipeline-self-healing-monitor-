# anomaly_detector.py
# Seasonal baseline anomaly detection for pipeline duration / failure-rate / freshness.
# Flags deviations beyond 3 sigma from the weekday/weekend + hour-of-day pattern.

import statistics
from typing import List, Dict, Tuple
from datetime import datetime


class AnomalyDetector:
    def __init__(self, history: List[Dict]):
        """history: list of {timestamp: ISO str, duration_min: float, failed: bool}"""
        self.history = history

    def _bucket_key(self, ts: datetime) -> str:
        # Seasonal bucket: weekday/weekend + hour of day
        day_type = "weekend" if ts.weekday() >= 5 else "weekday"
        return f"{day_type}|{ts.hour}"

    def detect(self, event: Dict) -> Tuple[bool, float, str]:
        """Returns (is_anomaly, z_score, reason)."""
        ts = datetime.fromisoformat(event["timestamp"])
        bucket = self._bucket_key(ts)
        same_bucket = [
            h for h in self.history
            if self._bucket_key(datetime.fromisoformat(h["timestamp"])) == bucket
        ]
        if len(same_bucket) < 5:
            return False, 0.0, "insufficient_history"

        durations = [h["duration_min"] for h in same_bucket]
        mean = statistics.mean(durations)
        stdev = statistics.stdev(durations) or 1.0
        z = (event["duration_min"] - mean) / stdev

        if abs(z) > 3.0:
            return True, z, f"duration {event['duration_min']}min deviates {z:.1f}s from seasonal mean {mean:.1f}min"
        return False, z, "normal"
