import os
import json
import argparse
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError

# Load environment variables from .env
load_dotenv()

# Define the Pydantic schema for structured output
class StartupFeedback(BaseModel):
    startup_name: str = Field(description="Name of the startup being evaluated")
    viability_score: int = Field(description="Viability score from 1 to 100 based on feasibility, market, and execution risks")
    strengths: list[str] = Field(description="Key strengths of the startup idea (minimum of 3 distinct points)")
    key_risks: list[str] = Field(description="Key risks or challenges the startup might face (minimum of 3 distinct points)")
    recommendations: list[str] = Field(description="Exactly two distinct, highly actionable recommendations for improvement")

# Pre-computed mock reviews for the 3 default ideas
MOCK_FEEDBACK = {
    "agridirect": {
        "startup_name": "AgriDirect",
        "viability_score": 78,
        "strengths": [
            "Bypasses inefficient traditional middlemen, increasing margins for both farmers and consumers.",
            "Uses dynamic logistics routing to minimize fuel cost and ensure produce freshness.",
            "WhatsApp integration provides a low-friction interface suitable for farmers with varying tech literacy."
        ],
        "key_risks": [
            "Logistical complexity of coordinating fragmented pickups from multiple smallholder farms.",
            "High customer acquisition cost (CAC) and trust barriers when onboarding traditional farmers.",
            "Perishable nature of inventory leaves very little margin for delivery delays or routing failures."
        ],
        "recommendations": [
            "Run a localized pilot in a single high-density agricultural cluster to refine pickup logistics before expanding geographically.",
            "Form partnerships with local farming cooperatives to onboard farmers in batches rather than individually, reducing trust barriers."
        ]
    },
    "privashield": {
        "startup_name": "PrivaShield",
        "viability_score": 82,
        "strengths": [
            "On-device processing protects user privacy and avoids high backend server hosting costs.",
            "Translating dense legal terms into plain English provides immediate, high-value utility to users.",
            "Automated 'Do Not Sell' opt-outs save users significant time and actively enforce data rights."
        ],
        "key_risks": [
            "High technical complexity of running accurate NLP models locally in a browser extension environment.",
            "Frequent changes to website layouts and privacy policies require continuous parser updates.",
            "Monetization could be challenging as consumers are historically reluctant to pay for privacy tools."
        ],
        "recommendations": [
            "Implement a freemium model where basic risk alerting is free, but automated opt-out submissions require a paid subscription.",
            "Establish a developer API to license the privacy policy parsing engine to enterprise clients for compliance monitoring."
        ]
    },
    "senifit": {
        "startup_name": "SeniFit",
        "viability_score": 75,
        "strengths": [
            "Addresses a clear, growing demographic (seniors) with a highly customized, accessible UI.",
            "Offline-first capability ensures usability in areas with weak cellular or Wi-Fi signals.",
            "On-device sensor feedback provides immediate safety adjustments without violating privacy."
        ],
        "key_risks": [
            "Adoption barriers due to lower technology comfort among seniors aged 65 and older.",
            "Hardware variance across devices makes on-device camera-based pose estimation hard to standardize.",
            "Potential medical liability if a user injures themselves while following the app's guidelines."
        ],
        "recommendations": [
            "Implement a 'family setup' feature allowing adult children to set up the app and view weekly progress, driving referral growth.",
            "Consult with legal experts to draft comprehensive liability disclaimers and seek certification or endorsement from physical therapy associations."
        ]
    }
}

def analyze_idea_with_gemini(name: str, description: str, industry: str) -> dict:
    """Analyze a startup idea using the Google Gemini API with structured JSON output."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set.")
    
    # Initialize the Gemini client
    client = genai.Client(api_key=api_key)
    
    system_instruction = (
        "You are an expert startup incubator mentor and venture capitalist. "
        "Your task is to analyze early-stage startup ideas submitted by students and provide structured feedback. "
        "Be objective, realistic, and highly critical but constructive. "
        "Evaluate the market viability, logistics/technical feasibility, and risk factors. "
        "You must return the response in JSON matching the requested schema."
    )
    
    prompt = (
        f"Startup Name: {name}\n"
        f"Industry: {industry}\n"
        f"Description:\n{description}\n\n"
        "Provide your analysis, ensuring you fill in all fields of the schema. "
        "Make sure to provide EXACTLY TWO recommendations."
    )
    
    # We use gemini-2.5-flash as the default model for structured analysis
    model_name = "gemini-2.5-flash"
    
    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        response_mime_type="application/json",
        response_schema=StartupFeedback,
        temperature=0.2
    )
    
    response = client.models.generate_content(
        model=model_name,
        contents=prompt,
        config=config
    )
    
    # Parse the response text as JSON
    return json.loads(response.text)

def main():
    parser = argparse.ArgumentParser(description="Aurstrat AI Mentor Prototype - Startup Idea Evaluator")
    parser.add_argument("--file", type=str, default="ideas.json", help="Path to input JSON file containing startup ideas")
    parser.add_argument("--idea", type=str, help="Raw description of a startup idea to evaluate")
    parser.add_argument("--name", type=str, default="Student Startup", help="Name of the startup (used with --idea)")
    parser.add_argument("--industry", type=str, default="General", help="Industry of the startup (used with --idea)")
    parser.add_argument("--output", type=str, default="results.json", help="Path to save JSON evaluation results")
    parser.add_argument("--mock", action="store_true", help="Force run in mock mode (no API key required)")
    
    args = parser.parse_args()
    
    # Decide whether to run in mock mode
    api_key_set = bool(os.getenv("GEMINI_API_KEY"))
    use_mock = args.mock or not api_key_set
    
    if use_mock:
        print("=" * 60)
        if not api_key_set:
            print("WARNING: GEMINI_API_KEY not found in environment.")
            print("Running in MOCK MODE with pre-computed professional reviews.")
        else:
            print("Running in MOCK MODE as requested.")
        print("=" * 60)
    else:
        print("=" * 60)
        print("Running in LIVE MODE using Gemini API (gemini-2.5-flash)...")
        print("=" * 60)
        
    results = []
    
    if args.idea:
        # Evaluate a single idea passed via command line
        idea_name = args.name
        idea_desc = args.idea
        idea_ind = args.industry
        
        print(f"\nAnalyzing '{idea_name}'...")
        if use_mock:
            # Check if we have a pre-computed mock for this specific name (case-insensitive)
            key = idea_name.lower().replace(" ", "")
            if key in MOCK_FEEDBACK:
                feedback = MOCK_FEEDBACK[key]
            else:
                feedback = {
                    "startup_name": idea_name,
                    "viability_score": 70,
                    "strengths": [
                        "Addresses a clear user pain point.",
                        "Innovative use of technology in this sector."
                    ],
                    "key_risks": [
                        "Market adoption and customer acquisition friction.",
                        "Potential competition from established players."
                    ],
                    "recommendations": [
                        "Conduct market surveys to validate customer willingness to pay.",
                        "Develop a minimal viable product (MVP) focusing on the core value proposition."
                    ]
                }
        else:
            try:
                feedback = analyze_idea_with_gemini(idea_name, idea_desc, idea_ind)
            except Exception as e:
                print(f"Error calling Gemini API: {e}")
                print("Falling back to mock response.")
                feedback = MOCK_FEEDBACK.get(idea_name.lower(), MOCK_FEEDBACK["agridirect"])
        
        results.append(feedback)
        print(json.dumps(feedback, indent=2))
        
    else:
        # Load multiple ideas from file
        if not os.path.exists(args.file):
            print(f"Error: Input file '{args.file}' not found.")
            return
            
        with open(args.file, "r") as f:
            ideas = json.load(f)
            
        print(f"Loaded {len(ideas)} startup ideas from '{args.file}'. Starting evaluations...")
        
        for idx, idea in enumerate(ideas):
            name = idea.get("name", f"Idea {idx+1}")
            desc = idea.get("description", "")
            industry = idea.get("industry", "General")
            idea_id = idea.get("id", name.lower())
            
            print(f"\n[{idx+1}/{len(ideas)}] Evaluating '{name}'...")
            
            if use_mock:
                feedback = MOCK_FEEDBACK.get(idea_id, MOCK_FEEDBACK["agridirect"])
            else:
                try:
                    feedback = analyze_idea_with_gemini(name, desc, industry)
                except Exception as e:
                    print(f"  Error calling Gemini API: {e}")
                    print("  Falling back to mock response.")
                    feedback = MOCK_FEEDBACK.get(idea_id, MOCK_FEEDBACK["agridirect"])
            
            results.append(feedback)
            print(f"  Viability Score: {feedback['viability_score']}/100")
            print(f"  Strengths: {len(feedback['strengths'])} identified")
            print(f"  Key Risks: {len(feedback['key_risks'])} identified")
            print(f"  Recommendations: {feedback['recommendations']}")
            
    # Save the consolidated results to output JSON file
    with open(args.output, "w") as f:
        json.dump(results, f, indent=2)
        
    print(f"\nEvaluations completed! Detailed results saved to '{args.output}'.")

if __name__ == "__main__":
    main()
