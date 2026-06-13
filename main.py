import time
from core.orchestrator import EnterpriseOrchestrator
from agents.curator import FoundryIQCurator

def main():
    print("="*70)
    print(" 🚀 MICROSOFT AGENTS LEAGUE: ENTERPRISE LEARNING SYSTEM ")
    print("="*70)
    time.sleep(1)

    # Initialize core system components
    orchestrator = EnterpriseOrchestrator()
    curator = FoundryIQCurator()

    print("\n[System] All Agents Online. Multi-step reasoning engine ready.")
    employee_id = input("\nEnter Employee ID to evaluate (e.g., EMP-001): ").strip()

    if not employee_id:
        print("[!] No ID provided. System shutting down.")
        return

    # 1. Run the Multi-Agent Orchestration (Planner -> Verifier)
    print("\n" + "-"*70)
    print(f"Executing Agentic Workflow for {employee_id}...")
    print("-"*70)
    
    workflow_result = orchestrator.run(employee_id)
    
    # 2. Check the firewall status
    if workflow_result.get("final_status") != "SUCCESS":
        print("\n[🚨] WORKFLOW HALTED: Security Verifier rejected the plan.")
        print("Reason:", workflow_result.get("verification_result", {}).get("violations"))
        return

    # 3. If approved, dynamically trigger the Curator
    plan = workflow_result.get("plan", {})
    target_cert = plan.get("target_certification")
    
    if target_cert:
        print("\n" + "-"*70)
        print("Triggering Foundry IQ Curator (Grounded Knowledge Retrieval)...")
        print("-"*70)
        time.sleep(1) # Simulated network delay for dramatic demo effect
        
        curator_response = curator.retrieve_study_materials(target_cert)
        
        # 4. Print the final, demo-ready output
        print("\n=== FINAL APPROVED STUDY DIRECTIVE ===")
        print(f"Employee ID : {employee_id}")
        print(f"Role        : {plan.get('role')}")
        print(f"Risk Status : {plan.get('system_assessment_status')}")
        
        print(f"\n[Execution Graph]")
        for step in plan.get("execution_graph", []):
            print(f" ✓ {step}")
            
        print(f"\n[Foundry IQ Grounded Materials]")
        if curator_response.get("status") == "SUCCESS":
            grounded = curator_response.get("grounded_content", {})
            print(f" >> Target Cert       : {grounded.get('cert_id')}")
            print(f" >> Focus Modules     : {', '.join(grounded.get('modules', []))}")
            print(f" >> Official Guidance : {grounded.get('official_guidance')}")
            print(f" >> Citation          : {curator_response.get('citation')}")
        else:
            print(" >> [!] Failed to retrieve approved materials.")

    print("\n" + "="*70)
    print(" ✅ ENTERPRISE WORKFLOW COMPLETE ")
    print("="*70)

if __name__ == "__main__":
    main()