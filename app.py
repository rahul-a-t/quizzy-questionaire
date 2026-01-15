import streamlit as st
import requests
from pypdf import PdfReader
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import logging
from requests.exceptions import ReadTimeout, ConnectionError
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(threadName)s - %(message)s",
)
# ---------------- CONFIG ----------------
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b" #deepseek-r1:1.5b"      # FAST + low memory
MAX_CHARS = 40000         # Larger chunks = fewer calls
MAX_THREADS = 5          # Safe for low-end CPUs

# ---------------- OLLAMA ----------------
def ollama(prompt, retries=2, timeout=600):
    logging.info("Calling Ollama (prompt size=%d)", len(prompt))

    for attempt in range(retries + 1):
        try:
            r = requests.post(
                OLLAMA_URL,
                json={
                    "model": MODEL,
                    "prompt": prompt,
                    "stream": False
                },
                timeout=timeout
            )
            r.raise_for_status()
            logging.info("Ollama response received")
            return r.json()["response"]

        except Exception as e:
            logging.warning(
                "Ollama attempt %d failed: %s", attempt + 1, e
            )

    return "[ERROR: Ollama timeout]"


def list_ollama_models():
    """
    Returns a list of installed Ollama model names.
    """
    r = requests.get("http://localhost:11434/api/tags", timeout=10)
    r.raise_for_status()
    return [m["name"] for m in r.json().get("models", [])]


def is_model_available(model_name):
    return model_name in list_ollama_models()

# ---------------- PDF ----------------
def read_pdfs(files):
    pages = []
    for file in files:
        reader = PdfReader(file)
        for i, page in enumerate(reader.pages):
            pages.append((file.name, i + 1, page.extract_text()))
    return pages

def chunk_pages(pages):
    chunks, buf = [], ""
    meta = []

    for fname, page, text in pages:
        tag = f"[{fname} | Page {page}]"
        if len(buf) + len(text) < MAX_CHARS:
            buf += f"\n{tag}\n{text}"
            meta.append(tag)
        else:
            chunks.append((buf, meta.copy()))
            buf, meta = f"\n{tag}\n{text}", [tag]

    if buf:
        chunks.append((buf, meta))

    return chunks

# ---------------- FAST SUMMARIZATION ----------------
def summarize_chunk(idx, text):
    logging.info("Summarizing chunk %d", idx)
    prompt = f"""
Summarize the following academic text.
Focus on facts, methods, and results.
Keep it concise.

{text}
"""
    summary = ollama(prompt)
    return idx, summary

def parallel_summarize(chunks):
    summaries = ["[ERROR: summarization failed]"] * len(chunks)

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        future_to_idx = {
            executor.submit(summarize_chunk, i, chunk[0]): i
            for i, chunk in enumerate(chunks)
        }

        for future in as_completed(future_to_idx):
            idx = future_to_idx[future]
            try:
                _, result = future.result()
                summaries[idx] = result
            except Exception as e:
                logging.exception(
                    "Summarization failed for chunk %s", idx
                )

    return summaries

# ---------------- QUIZ WITH SOURCES ----------------
def generate_quiz(summary, chunk_sources, n_questions):
    sources = "\n".join(
        f"CHUNK {i}: {', '.join(src)}"
        for i, src in enumerate(chunk_sources)
    )

    prompt = f"""
Create {n_questions} quiz questions from the summary.
Mix MCQs and short-answer questions.

For each question include:
- Question
- Type
- Source CHUNK number

FORMAT:
Q1: ...
Type: ...
Source: CHUNK X

SUMMARY:
{summary}

CHUNK SOURCES:
{sources}
"""
    return ollama(prompt)

# ---------------- STREAMLIT UI ----------------
st.title("Quizzy Fast Offline Quiz Generator (Multi-PDF)")

pdfs = st.file_uploader(
    "Upload one or more PDFs",
    type="pdf",
    accept_multiple_files=True
)

num_q = st.slider("Number of questions", 5, 20, 10)
if not is_model_available(MODEL):
    st.error(f"Ollama model '{MODEL}' is not installed.")
    st.stop()

if pdfs and st.button("Generate Quiz"):
    with st.spinner("📄 Reading PDFs..."):
        pages = read_pdfs(pdfs)

    with st.spinner(" Chunking text..."):
        chunks = chunk_pages(pages)

    with st.spinner(" Summarizing ..."):
        try:
            summaries = parallel_summarize(chunks)
        except Exception as e:
            st.error("LLM processing failed. Try reducing PDF size or threads.")
            st.stop()


    with st.spinner(" Creating global summary..."):
        global_summary = ollama("\n".join(summaries))

    with st.spinner(" Generating quiz..."):
        quiz = generate_quiz(
            global_summary,
            [c[1] for c in chunks],
            num_q
        )

    st.subheader(" Global Summary")
    st.write(global_summary)

    st.subheader("📝 Quiz")
    st.text(quiz)

    st.subheader("Validation Sources")
    for i, (_, sources) in enumerate(chunks):
        with st.expander(f"CHUNK {i}"):
            st.write(", ".join(sources))
