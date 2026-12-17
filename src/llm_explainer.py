# llm_explainer.py
# LLM-powered root-cause summary for CRITICAL / unknown failures only (cost-controlled).

from typing import Dict


class LLExplainer:
    def explain(self, event: Dict, classifier_output: Dict) -> str:
        """Build a concise prompt; call LLM only for CRITICAL/unknown failures."""
        prompt = (
            f"Pipeline failure root-cause summary.\n"
            f"Pipeline: {event.get('pipeline_name')}\n"
            f"Run ID: {event.get('run_id')}\n"
            f"Error code: {event.get('error_code')}\n"
            f"Category: {classifier_output.get('category')} (confidence {classifier_output.get('confidence')})\n"
            f"Logs (tail): { (event.get('logs') or '')[:1500] }\n"
            f"Provide a 2-3 sentence root-cause summary and recommended fix."
        )
        # Call your LLM endpoint here (Azure OpenAI / OpenAI).
        # Return the generated summary string.
        return prompt  # placeholder: replace with actual LLM call
