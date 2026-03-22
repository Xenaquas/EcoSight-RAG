# EcoSight RAG: Local Document Intelligence 📈
<p align="center"> 
  <img src="assets/Ecosight_Thumbnail.png" width="800" alt="EcoSight Thumbnail"/> 
  <br>
  <b>Ingest & Analyze Reports Instantly. 100% Private & Secure.</b>
</p>

---

## 📌 Project Overview
**EcoSight RAG** is a privacy-first Retrieval-Augmented Generation (RAG) system built to transform dense economic reports into actionable intelligence. Unlike cloud-based AI, EcoSight runs **100% locally**, ensuring that sensitive financial documents never leave your local environment—making it ideal for enterprise data governance.

---


## Project Evolution: 
*"This project evolved from my initial [Financial-RAG-CLI](https://github.com/Xenaquas/Financial-RAG-Economic-Report-Analyzer.git) prototype, moving from a terminal interface to a full Document Intelligence Console."*

---


## ⚖️ The Problem: The "Ctrl+F" Limitation
Traditional document search fails on 300+ page financial PDFs because:
* **No Semantic Context:** It looks for exact words, not meanings.
* **Information Overload:** Context is often buried in footnotes or disparate sections.
* **Privacy Risks:** Uploading proprietary reports to public APIs poses a massive data security risk.

**EcoSight** bridges this gap by using a local brain to understand context and provide exact citations with visual page previews.

---

## 🛠️ Tech Stack
* **UI Framework:** [Streamlit](https://streamlit.io/) – For the interactive intelligence console.
* **Orchestration:** [LangChain](https://www.langchain.com/) – Managing the RAG pipeline logic.
* **Inference Engine:** [Llama CPP](https://github.com/ggerganov/llama.cpp) – Powering **Gemma 3** locally (Port 8033).
* **Embeddings:** [Ollama](https://ollama.com/) – Using `nomic-embed-text` for CPU-optimized vectorization.
* **Vector Store:** [FAISS](https://github.com/facebookresearch/faiss) – For high-speed semantic retrieval.
* **PDF Processing:** [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/) – For text extraction and page rendering.

---

## 📂 Project Structure
```bash
EcoSight-RAG/
├── economic_data/          # 📄 Drop your PDF reports here
├── assets/                 # 🖼️ Project media (Thumbnail & Demo Video)
│   ├── Ecosight_Thumbnail.png
│   └── Ecosight.mp4
├── logs/                   # 🪵 Audit logs for document processing
│   └── ecosight_audit.log
├── app.py                  # 🚀 Main Streamlit application
├── requirements.txt        # 📦 Python dependencies
├── Llama_CPP.txt           # ⚙️ Configuration for Llama CPP server
└── README.md               # 📖 Documentation
```

---

🚀 Getting Started
1. **Model Setup**
Embeddings: Ensure Ollama is running and pull the model:

Bash
ollama pull nomic-embed-text
LLM: Start your Llama CPP server with Gemma 3 on port 8033.

2. **Installation**
Clone the repository
```bash
git clone https://github.com/Xenaquas/EcoSight-RAG.git
```

Install dependencies
```bash
pip install -r requirements.txt
```

3. **Run the App**
```bash
streamlit run app.py
```
---

## 🔮 Future Scope (V3 & Beyond)
- Multi-Modal Intelligence: Interpreting charts and tables directly from the PDF pages.
- Live SQL Integration: Augmenting static PDF data with real-time database queries.
- Auto-Summary Agents: Generating one-page executive summaries for entire directories of reports.
- Advanced Data Governance: Integrating role-based access for document indexing.

## 📬 Contact
Let's connect and talk about Data Science, AI, and building intelligent tools!

- Email: hmsk.tech@gmail.com
- GitHub: [Xenaquas](https://github.com/Xenaquas)
- LinkedIn: [Hamza Shaikh](www.linkedin.com/in/hamza-shaikh-ds)