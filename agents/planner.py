import json
import os
from typing import Dict

class ReWOOPlanner:
    def __init__(self, schema_path: str = "../data/fabric_schema.json"):
        # We load the Fabric IQ ontology as our absolute source of truth
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.schema_path = os.path.join(base_dir, schema_path)
        self.ontology = self._load_ontology()

    def _load_ontology(self) -> Dict:
        """Loads the synthetic enterprise data contract."""
        try:
            with open(self.schema_path, 'r') as f:
                return json.load(f).get("enterprise_learning_ontology", {})
        except Exception as e:
            print(f"[!] Error loading Fabric IQ ontology: {e}")
            return {}

    def generate_symbolic_plan(self, employee_id: str) -> Dict:
        """
        The ReWOO Planner: Deterministically maps employee gaps to certification requirements
        before generating an execution graph. No hallucination allowed.
        """
        print(f"[*] ReWOO Planner initialized for {employee_id}...")

        # 1. Retrieve the employee's current state
        learners = self.ontology.get("synthetic_learners", [])
        employee = next((l for l in learners if l["employee_id"] == employee_id), None)

        if not employee:
            return {"status": "error", "message": "Employee not found in secure schema."}

        # 2. Retrieve the strict certification constraints
        certs = self.ontology.get("certifications", [])
        target_cert = next((c for c in certs if c["cert_id"] == employee["target_certification"]), None)

        if not target_cert:
            return {"status": "error", "message": "Target certification constraints missing."}

        # 3. Calculate mathematical gaps (Zero AI Guesswork)
        gap_hours = target_cert["recommended_study_hours"] - employee["hours_studied_to_date"]
        score_gap = target_cert["pass_threshold_score"] - employee["historical_practice_score_avg"]

        # 4. Formulate the Symbolic Plan
        plan = {
            "employee_id": employee_id,
            "role": employee["role_id"],
            "target_certification": target_cert["name"],
            "system_assessment_status": "AT RISK" if score_gap > 0 else "ON TRACK",
            "execution_graph": [
                f"[Tool: Calendar] Schedule {max(0, gap_hours)} focus hours for study.",
                f"[Tool: Content Retrieval] Fetch practice modules for: {', '.join(target_cert['skills_covered'])}.",
                f"[Tool: Assessment] Generate mock exam to close the {max(0, score_gap)}% proficiency gap."
            ]
        }

        return plan

# For local isolated testing
if __name__ == "__main__":
    planner = ReWOOPlanner()
    plan_output = planner.generate_symbolic_plan("EMP-001")
    print(json.dumps(plan_output, indent=2))