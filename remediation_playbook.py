# remediation_playbook.py
# Auto-healing playbooks with guardrails: only transient failures auto-heal;
# data-quality and config issues block and page a human.

from typing import Dict
from .failure_classifier import FailureClassifier


class RemediationEngine:
    def __init__(self, classifier: FailureClassifier, adf_client, databricks_client):
        self.classifier = classifier
        self.adf = adf_client
        self.databricks = databricks_client

    def heal(self, event: Dict) -> Dict:
        category, confidence = self.classifier.classify(event)
        action = {
            "event_id": event.get("run_id"),
            "category": category,
            "confidence": confidence,
            "action_taken": None,
            "auto_healed": False,
        }

        if category == "transient" and confidence >= 0.8:
            action["action_taken"] = "retry_pipeline"
            action["auto_healed"] = True
            self.adf.rerun_pipeline(event["pipeline_name"], event["run_id"])
        elif category == "config":
            action["action_taken"] = "page_owner"
        elif category == "data_quality":
            action["action_taken"] = "block_and_page_data_engineer"
        else:
            action["action_taken"] = "llm_explain_and_page"

        return action
