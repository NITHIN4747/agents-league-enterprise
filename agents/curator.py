import json

class FoundryIQCurator:
    def __init__(self):
        # In a production environment, this uses Azure AI Search via Foundry IQ.
        # Per hackathon rules, we are using a synthetic grounding dataset.
        self.synthetic_knowledge_base = {
            "Developing Solutions for Microsoft Azure": {
                "cert_id": "AZ-204",
                "modules": ["API Development", "Azure Functions", "Storage"],
                "official_guidance": "Focus heavily on Azure Functions triggers and Cosmos DB bindings. 1-2 hours daily focused study recommended.",
                "source": "Foundry IQ: Engineering Certification Enablement Guide (Synthetic)"
            },
            "Designing and Implementing Microsoft DevOps Solutions": {
                "cert_id": "AZ-400",
                "modules": ["CI/CD", "Monitoring", "GitHub Actions"],
                "official_guidance": "Ensure strong understanding of GitHub Actions YAML syntax and secure secret management.",
                "source": "Foundry IQ: Engineering Certification Enablement Guide (Synthetic)"
            }
        }

    def retrieve_study_materials(self, target_certification: str) -> dict:
        """
        Simulates agentic retrieval from Microsoft Foundry IQ.
        Returns grounded, cited answers to prevent LLM hallucination.
        """
        print(f"[*] Curator Agent querying Foundry IQ for '{target_certification}'...")
        
        data = self.synthetic_knowledge_base.get(target_certification)
        
        if data:
            return {
                "status": "SUCCESS",
                "grounded_content": data,
                "citation": data["source"]
            }
        else:
            return {
                "status": "FAILED",
                "message": "SECURITY BLOCK: No grounded content found in approved organizational knowledge base.",
                "citation": "None"
            }

# Local Testing
if __name__ == "__main__":
    curator = FoundryIQCurator()
    # Testing with the exact string outputted by our Planner Agent earlier
    result = curator.retrieve_study_materials("Developing Solutions for Microsoft Azure")
    print(json.dumps(result, indent=2))