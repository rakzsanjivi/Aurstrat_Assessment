# Failure Analysis Report
**Project**: AI Mentor Feature  
**Author**: AI Engineering Team, Aurstrat Technology  
**Date**: July 5, 2026  

---

## 1. Failure Scenario: The Highly Regulated / Deep Tech Startup

### The Input Idea
A student submits the following startup idea (approx. 180 words):
> "GeneEditExpress is a direct-to-consumer biotechnology service that offers customized, CRISPR-based home gene-editing kits targeting minor genetic health issues, such as hereditary lactose intolerance or mild caffeine sensitivity. Customers upload their genetic data (from services like 23andMe), and our automated lab synthesizes engineered lipid nanoparticles containing the CRISPR payload. The kit is shipped directly to their home with simple instructions for self-administration via an inhaler or topical gel, avoiding expensive clinical visits."

### The Poor/Misleading AI Feedback
The prompt-engineered prototype evaluates the idea and generates the following structured feedback:
* **Viability Score**: `84/100` (Highly Viable)
* **Strengths**: 
  * "Pioneers direct-to-consumer genetic customization."
  * "Eliminates high medical clinic overhead, making gene editing affordable."
  * "Strong addressable market since lactose intolerance affects millions."
* **Key Risks**: 
  * "Logistical challenges in cold-chain shipping of lipid nanoparticles."
  * "Potential competition from established genetic research companies."
  * "Customer hesitation around self-administration."
* **Recommendations**:
  * "Launch a target marketing campaign on social media to build trust with biohacking communities."
  * "Set up a Shopify store with subscription pricing to build recurring revenue."

---

## 2. Root Cause Analysis (Why It Failed)

This failure occurs due to three main limitations of a prompt-engineered foundation model:

1. **Lack of Specialized Regulatory Domain Knowledge**:
   The base model (`gemini-2.5-flash`) possesses general knowledge of CRISPR and business, but it lacks the deep, up-to-date legal understanding of FDA regulations, Clinical Trial Phases, and biosafety protocols. It does not realize that shipping self-administrable gene editing materials is illegal under current FDA rules.
2. **Regulatory Hallucination & Optimism Bias**:
   LLMs are trained to be helpful and constructive. The system prompt instructs the AI to be an "encouraging startup mentor." The model focuses on the market potential (lactose intolerance affects millions) and technical description (CRISPR/nanoparticles) and overlooks the massive regulatory wall, treating legal compliance as a minor risk.
3. **Absence of Real-time Legal/Clinical Database Access**:
   Because it lacks integration with regulatory databases (such as ClinicalTrials.gov, FDA registries, or patent databases), the model cannot check if such a technology has ever been approved for consumer use, nor can it evaluate the extreme safety risks of self-administered gene therapies.

---

## 3. Potential Business Impact

If Aurstrat Technology deploys this version of the AI Mentor without guardrails, the business consequences could be severe:

* **Reputational Loss**: Professional advisors, mentors, and professors using the Aurstrat platform will quickly identify the feedback as dangerously naive and scientifically irresponsible, causing Aurstrat to lose credibility in the academic and startup ecosystem.
* **Liability & Safety Hazards**: If a student acts on the AI's optimistic advice and attempts to synthesize or purchase unregulated bio-agents, they could face severe health hazards. Aurstrat could be held legally liable for offering unauthorized and dangerous medical/business advice without appropriate disclaimers.
* **Wasted Student Capital**: Students might invest time, energy, and limited savings pursuing an idea that is legally and scientifically impossible, leading to frustration and distrust in Aurstrat’s tools.

---

## 4. Mitigation & Future Improvements

To prevent such failures as the platform grows, we propose a three-tiered improvement roadmap:

### Phase 1: Contextual Guardrails & Negative Constraints (Short-Term)
We can update our system prompt with explicit instructions to detect highly regulated industries (e.g., Biotech, FinTech, Medical Devices, Defense Tech) and apply negative constraints:
* Force the model to penalize viability scores (capping them at `45/100` if regulatory approval is required but unaddressed).
* Inject a mandatory warning notice in the recommendations field: *"Consult with legal and regulatory counsel before building this product."*

### Phase 2: Industry Classifier & Domain Routing (Medium-Term)
Develop a lightweight classifier that inspects the startup category:
```
           [Student Startup Idea]
                     │
         [Industry Classifier LLM]
          /          │          \
   [AgTech/SaaS]  [FinTech]   [Biotech/Med]
        │            │             │
  [Standard Prompt]  │       [Specialized Prompt]
                     │             │
             [RAG: SEC/Compliance] [RAG: FDA/ClinicalTrials]
```
Ideas flagged as Biotech or FinTech will use customized system prompts that focus heavily on compliance, legal liabilities, and technical feasibility, rather than just market size.

### Phase 3: Hybrid RAG Integration (Long-Term)
Incorporate external APIs to supply factual context during the evaluation:
* **Medical/Biotech**: Connect to PubMed and ClinicalTrials.gov to pull data on current trial phases.
* **Intellectual Property**: Query the USPTO patent database to verify if the technology is patentable or heavily litigated.
* **Financial Services**: Inject FINRA and SEC compliance guidelines into the model's context window.
