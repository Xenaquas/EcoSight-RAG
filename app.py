import os
import time
import logging
import fitz  # PyMuPDF
import streamlit as st
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain_ollama import OllamaEmbeddings  # Optimized for Embeddings
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate

# --- 1. SYSTEM LOGGING & CONFIG ---
logging.basicConfig(filename="logs/ecosight_audit.log", level=logging.INFO, format="%(asctime)s | %(message)s")
st.set_page_config(page_title="EcoSight RAG", page_icon="📈", layout="wide")


# --- 2. ENGINE INITIALIZATION (Hybrid Model) ---
@st.cache_resource
def get_brain():
    # Response Model: Gemma 3 via Llama CPP (Port 8033)
    llm = ChatOpenAI(
        model="eco-chat",
        openai_api_base="http://127.0.0.1:8033/v1",
        openai_api_key="sk-no-key-required",
        streaming=True
    )

    # Embedding Model: Ollama (Default Port 11434) - CPU Optimized
    # Make sure to run 'ollama pull nomic-embed-text'
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    return embeddings, llm


embeddings, llm = get_brain()


def get_pdf_page_image(pdf_path, page_num):
    try:
        doc = fitz.open(pdf_path)
        page = doc.load_page(page_num)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        return pix.tobytes("png")
    except:
        return None


# --- 3. SIDEBAR: THE CONSOLE ---
with st.sidebar:
    st.title("🛡️ EcoSight Console")

    with st.container(border=True):
        st.subheader("📊 Session Metrics")
        col1, col2 = st.columns(2)
        col1.metric("Response Engine", "Llama CPP")
        col2.metric("Latency", f"{st.session_state.get('last_latency', 0):.2f}s")

    if "last_context" in st.session_state:
        st.divider()
        st.subheader("📖 Document Citations")
        for idx, doc in enumerate(st.session_state.last_context):
            with st.expander(f"Ref {idx + 1}: Pg {doc.metadata.get('page', 0) + 1}"):
                st.caption(f"Source: {os.path.basename(doc.metadata.get('source', 'Unknown'))}")
                img = get_pdf_page_image(doc.metadata.get('source'), doc.metadata.get('page', 0))
                if img: st.image(img, use_container_width=True)
                st.info(f"Snippet: {doc.page_content[:250]}...")

    with st.container(border=True):
        if st.button("🔄 Refresh Knowledge Base", use_container_width=True):
            with st.spinner("Indexing documents..."):
                if not os.path.exists("./economic_data"): os.makedirs("./economic_data")
                loader = PyPDFDirectoryLoader("./economic_data")
                # Precise chunking for CPU efficiency
                docs = loader.load_and_split(RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100))
                st.session_state.vectors = FAISS.from_documents(docs, embeddings)
                st.success("Knowledge Base Indexed!")

# --- 4. MAIN CHAT & CITATION LOGIC ---
st.title("💡 EcoSight: Intelligent RAG")
st.markdown("---")

if "messages" not in st.session_state: st.session_state.messages = []
for m in st.session_state.messages:
    with st.chat_message(m["role"]): st.markdown(m["content"])

if query := st.chat_input("Ask about economic reports..."):
    st.session_state.messages.append({"role": "user", "content": query})
    with st.chat_message("user"):
        st.markdown(query)

    if "vectors" not in st.session_state:
        st.error("Please refresh knowledge base in the sidebar first.")
    else:
        with st.chat_message("assistant"):
            # Retrieval with Citations
            retriever = st.session_state.vectors.as_retriever(search_kwargs={"k": 3})
            relevant_docs = retriever.invoke(query)
            st.session_state.last_context = relevant_docs

            context = "\n\n".join(
                [f"[Source: {os.path.basename(d.metadata['source'])}, Page: {d.metadata['page'] + 1}]\n{d.page_content}"
                 for d in relevant_docs])

            prompt = ChatPromptTemplate.from_template("""
            You are a professional economic assistant. Answer strictly based on the provided context. 
            Always mention which Source and Page number you are referring to in your answer.

            Context: {context}
            Question: {input}
            """)
            chain = prompt | llm

            start_time = time.time()
            full_response = st.write_stream(chain.stream({"context": context, "input": query}))
            latency = time.time() - start_time

            st.session_state.last_latency = latency
            st.session_state.messages.append({"role": "assistant", "content": full_response})
            st.rerun()