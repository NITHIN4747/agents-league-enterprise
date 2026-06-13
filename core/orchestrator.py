import sys
import os
from typing import Dict, TypedDict, Optional

# Ensure we can import from our local agents directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langgraph.graph import StateGraph, END
from agents.planner import ReWOOPlanner
from agents.verifier import CriticVerifier

# 1. Define the memory state that gets passed between our agents
class AgentState(TypedDict):
    employee_id: str
    plan: Optional[Dict]
    verification_result: Optional[Dict]
    final_status: str

class EnterpriseOrchestrator:
    def __init__(self):
        self.planner = ReWOOPlanner()
        self.verifier = CriticVerifier()
        self.graph = self._build_graph()

    # 2. Define the Agent Nodes
    def _plan_node(self, state: AgentState):
        print(f"\n[Orchestrator] Delegating to Planner for {state['employee_id']}...")
        plan = self.planner.generate_symbolic_plan(state["employee_id"])
        return {"plan": plan}

    def _verify_node(self, state: AgentState):
        print("[Orchestrator] Passing plan to Verifier...")
        verification = self.verifier.verify_plan(state["plan"])
        return {"verification_result": verification}

    # 3. Define the routing logic (The Decision Engine)
    def _routing_logic(self, state: AgentState):
        if state["verification_result"]["status"] == "APPROVED":
            return "execute"
        else:
            return "reject"

    def _execute_node(self, state: AgentState):
        print("[Orchestrator] ✅ Plan Approved. Ready to execute calendar & content API tools.")
        return {"final_status": "SUCCESS"}

    def _reject_node(self, state: AgentState):
        print("[Orchestrator] 🚨 Plan Rejected by Firewall. Halting execution.")
        return {"final_status": "FAILED - Security Block"}

    # 4. Wire the graph together
    def _build_graph(self):
        workflow = StateGraph(AgentState)

        # Add all our nodes
        workflow.add_node("planner", self._plan_node)
        workflow.add_node("verifier", self._verify_node)
        workflow.add_node("execute", self._execute_node)
        workflow.add_node("reject", self._reject_node)

        # Map the flow
        workflow.set_entry_point("planner")
        workflow.add_edge("planner", "verifier")
        
        # Add the conditional branching logic based on the Verifier's response
        workflow.add_conditional_edges(
            "verifier",
            self._routing_logic,
            {
                "execute": "execute",
                "reject": "reject"
            }
        )
        workflow.add_edge("execute", END)
        workflow.add_edge("reject", END)

        return workflow.compile()

    def run(self, employee_id: str):
        print(f"\n=== Starting Enterprise Learning Workflow for {employee_id} ===")
        initial_state = {
            "employee_id": employee_id, 
            "plan": None, 
            "verification_result": None, 
            "final_status": "PENDING"
        }
        result = self.graph.invoke(initial_state)
        print(f"=== Final Workflow Status: {result['final_status']} ===\n")
        return result

# Local isolated testing
if __name__ == "__main__":
    orchestrator = EnterpriseOrchestrator()
    orchestrator.run("EMP-001")