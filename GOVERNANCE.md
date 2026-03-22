# 🛡️ Data Governance & Compliance Framework

## Overview
As a Data Analyst in a Data Governance team, EcoSight RAG was designed with a **"Security-by-Design"** philosophy. This framework outlines how the application aligns with modern data privacy standards (GDPR / DPDP Act).

## 1. Data Sovereignty
* **Local Inference:** By using **Llama CPP** and **Ollama**, no data is transmitted to third-party APIs (OpenAI, Anthropic). This mitigates the risk of proprietary financial data being used for external model training.
* **Zero-Cloud Footprint:** All document embeddings (FAISS) and vector indices are stored in the local `/vectors` directory, ensuring they remain behind the corporate firewall.

## 2. Auditability
* **Citations & Traceability:** Every response is paired with a specific source and page number, preventing "AI Hallucinations" and providing a clear audit trail for financial verification.
* **Logging:** The `ecosight_audit.log` tracks all ingestion and retrieval activities, allowing for internal compliance reviews of how data is being queried.

## 3. Risk Mitigation
* **Environment Isolation:** The project uses isolated virtual environments to prevent dependency conflicts and potential security vulnerabilities in the software supply chain.