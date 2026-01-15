
---

# 📄 Quizzy -  Fast & Open Source Offline Quiz Generator 

A **fully offline, open-source application** that converts one or more **research paper / textbooks / PDFs** into **quiz questions** using **local open-source LLMs via Ollama**.
Designed to be **fast, accurate, privacy-preserving**, and **usable on low-end systems**.

---

## 🚀 Why This Project Was Developed

Most existing AI quiz or document-analysis tools suffer from one or more of the following issues:

* ❌ Require **internet access**
* ❌ Send **private research papers to cloud APIs**
* ❌ Depend on **paid or proprietary LLMs**
* ❌ Are **too slow** for practical academic use
* ❌ Provide **no traceability** for generated questions
* ❌ Do not scale well on **low-end hardware**

This project was developed to solve these problems by providing:

✅ **100% offline execution**
✅ **Fully open-source stack**
✅ **Fast performance with multithreading**
✅ **Support for multiple PDFs at once**
✅ **Source-traceable quiz questions for validation**
✅ **Low-RAM & CPU-friendly operation**

It is intended for:

* Researchers
* Educators
* Students
* Universities
* Offline / air-gapped environments
* Privacy-sensitive domains

---

## ✨ Key Features

* 📚 **Multi-PDF Support** – Upload and process multiple research papers together
* ⚡ **Fast Execution** – Parallel summarization using multithreading
* 🧠 **Summarization → Quiz Pipeline** – Improves accuracy and reduces hallucinations
* 🔍 **Source Traceability** – Each question cites the chunk/page it came from
* 📴 **Fully Offline** – Runs without internet after initial setup
* 🧩 **Low-End Friendly** – Optimized for systems with limited RAM & CPU
* 🎛️ **Configurable Models** – Use any Ollama-supported open LLM
* 🖥️ **Simple Streamlit UI**

---

## 🏗️ Architecture Overview

```
Multiple PDFs
   ↓
Text Extraction
   ↓
Large Chunking (optimized)
   ↓
Parallel Chunk Summarization (ThreadPoolExecutor)
   ↓
Global Merged Summary
   ↓
Quiz Generation (Single LLM Call)
   ↓
Questions with Source Chunk References
```

This design minimizes LLM calls while preserving factual grounding.

---

## 🧠 Models Supported (Offline via Ollama)

Recommended models for best performance:

| Model       | RAM   |  Notes                    |
| ----------- | ----- |  ------------------------ |
| `phi3:mini` | ~3 GB |  Best for low-end systems |
| `llama3:8b` | ~8 GB |  Higher quality, slower   |
| `deepseek-r1:1.5b` | ~1 GB |  Lower quality, faster   |

---

## 🧰 Tech Stack

* **Python 3.9+**
* **Streamlit** – UI
* **Ollama** – Local LLM runtime
* **Open-source LLMs** (LLaMA, Mistral, Phi, Deepseek)
* **PyPDF** – PDF parsing
* **ThreadPoolExecutor** – Multithreading

---

## 🔧 Installation

### 1️⃣ Install Ollama

Download from:

```
https://ollama.com
```

Pull a model:

```bash
ollama pull phi3:mini
```

---

### 2️⃣ Install Python Dependencies

```bash
pip install streamlit pypdf requests
```

---

## ▶️ Run the App

```bash
streamlit run app_fast.py
```

Open your browser at:

```
http://localhost:8501
```

---

## 📝 How Source Validation Works

* Each chunk of text is tagged with:

  ```
  [filename | page number]
  ```
* Summaries preserve chunk identifiers
* Quiz questions explicitly cite:

  ```
  Source: CHUNK X
  ```
* Users can manually inspect the original text for verification

This makes the system **auditable and suitable for academic use**.

---

## ⚡ Performance Expectations

| Scenario           | Time           |
| ------------------ | -------------- |
| Single 10-page PDF | ~45–90 seconds |
| Multiple PDFs      | ~1–2 minutes   |
| Low-end laptop     | ✅ Usable       |
| Internet required  | ❌ No           |

---

## 🔓 Open Source & Licensing

This project is **fully open source**.

### Open-Source Principles

* No proprietary APIs
* No vendor lock-in
* Fully modifiable
* Community-driven improvements encouraged

### Suggested License

**MIT License**
You are free to:

* Use
* Modify
* Distribute
* Embed in academic or commercial projects


---

## 🧪 Intended Use Cases

* University quiz generation
* Exam preparation
* Research comprehension
* Teaching assistance
* Offline academic analysis
* Secure / air-gapped environments

---

## 🚧 Known Limitations

* Quality depends on the selected LLM
* Extremely large PDFs may require chunk size tuning
* No embeddings (by design, to reduce RAM usage)

---

## 🛣️ Future Improvements (Optional)

* Turbo vs Accurate mode toggle
* Bloom’s taxonomy-based question generation
* Automatic answer keys
* Difficulty control
* JSON export
* Desktop executable (PyInstaller)
* Embedding-based validation (still offline)

---

## 🤝 Contributing

Contributions are welcome!

You can help by:

* Improving prompts
* Adding Gradio UI
* Adding tests
* Optimizing chunking logic
* Improving low-RAM performance

---

## 📜 Disclaimer

This tool assists learning and comprehension.
It should **not replace human judgment** in academic evaluation or assessment design.

---

## ⭐ Final Note

If you value:

* Privacy
* Open science
* Offline AI
* Practical academic tooling

Then this project was built **for you**.


