# Architecture Decision Report (ADR)
**Project**: AI Mentor Feature  
**Author**: AI Engineering Team, Aurstrat Technology  
**Status**: Approved / Implemented  
**Date**: July 5, 2026  

---

## 1. Context and Problem Statement
Aurstrat Technology is introducing an "AI Mentor" feature to evaluate early-stage startup ideas (approximately 200 words) submitted by students. The system must output structured feedback, including a Startup Viability Score, Key Risks, Strengths, and exactly two actionable recommendations. 

As a startup, the engineering decisions must align with strict business constraints:
* **Timeline**: MVP expected within **two weeks**.
* **Budget**: **Near-zero infrastructure budget**; must use free-tier APIs or open-source local resources.
* **Resources**: Small development team with **limited Machine Learning (ML) expertise**.
* **Scale**: The solution must remain **highly maintainable** and cost-effective as the user base grows.

---

## 2. Evaluation of Strategies
We evaluated three architectural approaches: **Fine-tuning**, **Retrieval-Augmented Generation (RAG)**, and **Prompt Engineering** against Aurstrat's constraints.

### Approach 1: Fine-tuning a Large Language Model
This involves training a pre-existing open-source model (e.g., Llama-3-8B) on a custom dataset of startup evaluations.
* **Pros**: Offers complete control over style, vocabulary, and tone. Allows local hosting without external API dependencies.
* **Cons**:
  * Requires a large, high-quality labeled dataset (hundreds of startup ideas and expert feedback), which we do not have.
  * Significant ML engineering expertise is required for training pipelines, hyperparameter tuning, and evaluation.
  * High compute costs for training (GPUs) and hosting (expensive cloud instances with GPUs like NVIDIA A10G/A100), violating the near-zero budget constraint.
  * Development and testing cannot be completed within the 2-week MVP timeline.

### Approach 2: Retrieval-Augmented Generation (RAG)
This involves pairing a base LLM with an external database containing startup case studies, market research, and business frameworks, retrieving relevant context dynamically before generating feedback.
* **Pros**: Grounds model feedback in actual historical data, reducing generic responses.
* **Cons**:
  * Requires setting up and maintaining vector databases (e.g., Pinecone, ChromaDB, or pgvector) and embedding/ingestion pipelines.
  * Increased architectural complexity (retrieval chunking strategies, vector search latency, index updates).
  * High setup time that eats into the 2-week timeline.
  * Inefficient for early-stage evaluations where abstract reasoning, general business frameworks, and logical synthesis (strengths/risks) are more critical than retrieving specific proprietary documents.

### Approach 3: Prompt Engineering with a Foundation Model API
This involves crafting specific, structured instructions (system prompts) and utilizing a state-of-the-art foundation model (e.g., Gemini 2.5 Flash) via a free-tier developer API.
* **Pros**:
  * **Zero Setup Cost**: Utilizes Google's Gemini API free tier, matching the near-zero budget.
  * **Ultra-Fast Development**: Prototype can be built in days, easily meeting the 2-week deadline.
  * **No ML Expertise Required**: Interaction is handled via standard HTTP REST or official Python SDKs.
  * **Built-in Structure**: Native support for Pydantic/JSON schemas (`response_schema`), guaranteeing 100% parseable structured outputs.
  * **High Base Capabilities**: Modern foundation models are pre-trained on vast business, economic, and technical text, showing high reasoning capabilities out-of-the-box.
* **Cons**:
  * Dependent on external API availability and subject to rate limits on the free tier.
  * Limited to the pre-existing knowledge cutoff of the model.

---

## 3. Comparison Matrix

| Criteria | Fine-tuning | Retrieval-Augmented Generation (RAG) | Prompt Engineering (Recommended) |
| :--- | :--- | :--- | :--- |
| **Development Effort** | Extremely High (Weeks/Months) | Moderate (1–2 Weeks) | Very Low (1–2 Days) |
| **Infrastructure Cost** | High (GPU Training & Hosting) | Low-to-Moderate (Vector DB hosting) | **Zero (Free-tier APIs)** |
| **Required ML Expertise** | Expert | Intermediate | **Beginner / Full-Stack** |
| **Time-to-Market** | 1–2 Months | 2 Weeks | **< 3 Days** |
| **Output Structure Control** | Difficult to guarantee | Moderate (requires post-parsing) | **Guaranteed (JSON Schema)** |
| **Maintenance Overhead** | High (retraining, model drift) | Moderate (syncing data indexes) | **Low (prompt adjustments)** |

---

## 4. Architectural Decision
We have selected **Approach 3: Prompt Engineering using the Google Gemini API (gemini-2.5-flash)**.

### Rationale:
1. **Constraint Alignment**: It is the only strategy that satisfies the combination of a 2-week timeline, zero infrastructure budget, and lack of specialized ML engineering resources.
2. **Quality and Structure**: By using Gemini's native structured JSON schemas (via `response_schema`), we eliminate the fragile regex or string parsing code typical of older LLM integrations. The API guarantees that outputs strictly match our Pydantic model (`StartupFeedback`).
3. **Maintainability**: Enhancing the AI mentor's capabilities (e.g., tailoring to specific business models) is as simple as updating the system instructions. This allows rapid product iteration based on student feedback.
4. **Future Path**: If Aurstrat later amasses a proprietary corpus of business guidelines, we can seamlessly overlay a RAG pipeline (Approach 2) on top of this prompt-engineered foundation, preserving the core application logic.
