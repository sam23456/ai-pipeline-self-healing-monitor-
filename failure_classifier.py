# failure_classifier.py
# Classifies pipeline failures into: transient / data_quality / config / unknown.

from typing import Dict, Tuple
import re


class FailureClassifier:
    TRANSIENT_CODES = {
        "SPARK_OOM_RETRYABLE",
        "CLUSTER_LOST",
        "NETWORK_TIMEOUT",
        "ADF_THROTTLED",
    }
    DATA_QUALITY_CODES = {
        "SCHEMA_MISMATCH",
        "NULL_VIOLATION",
        "TYPE_CAST_FAILURE",
    }

    def classify(self, event: Dict) -> Tuple[str, float]:
        """Return (category, confidence)."""
        error_code = event.get("error_code", "").upper()
        logs = event.get("logs", "") or ""

        if error_code in self.TRANSIENT_CODES:
            return "transient", 0.95
        if error_code in self.DATA_QUALITY_CODES:
            return "data_quality", 0.90
        if re.search(r"OutOfMemoryError", logs, re.I):
            return "transient", 0.70
        if re.search(r"permission|unauthorized|403", logs, re.I):
            return "config", 0.85
        return "unknown", 0.30
