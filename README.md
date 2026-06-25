<div align="center">
  <a href="https://youtu.be/nUb_gZYgicY">
    <img src="https://img.youtube.com/vi/nUb_gZYgicY/0.jpg" alt="Unlimited-OCR Tutorial: Read Any Document 100% Free! (Ollama Setup)">
  </a>
  <h3>📺 <a href="https://youtu.be/nUb_gZYgicY">Watch the full tutorial on YouTube</a></h3>
</div>

# Read Any Document 100% Free - Unlimited-OCR + Ollama Setup

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit Badge"/>
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white" alt="Ollama Badge"/>
  <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face Badge"/>
</p>

---

## 📖 Introduction
**Unlimited OCR Works** is a high-performance, visual pipeline that bridges Baidu's state-of-the-art **Unlimited-OCR** (via Hugging Face Gradio API) and local **Ollama** LLMs (`llama3.2:1b`) to transcribe and instantly structure documents into clean Markdown. 

The entire logic is compiled into a single file of **under 100 lines of code** (`app.py`), achieving maximum efficiency with zero fluff.

---

## ⚡ Key Features
- **🎯 Precise OCR**: Uses Baidu's Unlimited-OCR model for detailed document transcription.
- **🧠 Local LLM Structuring**: Post-processes raw OCR outputs locally with Ollama (configured to use fast models like `llama3.2:1b` with `think=false`).
- **🎛️ Streamlit Dashboard**: A native Web UI featuring a side-by-side layout, image visualization, and instant status monitoring.
- **📝 Automated Output saving**: Writes parsed tables directly to `output.md` on every run.

---

## 🛠️ Tech Stack & Dependencies
- **Core Engine**: `gradio_client` (Baidu Space connection)
- **Structuring**: `ollama` (Official Python SDK client)
- **Frontend**: `streamlit` (UI rendering)
- **Image handling**: `pillow` (mock receipt builder)

---

## 🚀 Setup & Launch (Under 10 Seconds)

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Verify local Ollama is Running
Make sure the local Ollama server is running and the model is downloaded:
```powershell
ollama run llama3.2:1b
```

### 3. Launch App
```powershell
streamlit run app.py
```

---

## 📂 File Architecture
```bash
📂 Unlimited OCR
 ├── 📄 app.py              # Consolidated frontend and pipeline (<100 lines)
 ├── 📄 requirements.txt    # Minimal dependencies list
 ├── 📄 output.md           # Dynamically saved pipeline result
 └── 📄 README.md           # System documentation
```

---

## 💡 Real-world Use Cases

<details>
<summary><b>📋 1. Invoice & Receipt Parsing</b></summary>
Automatically extracts financial receipts, totals, tax, server, and quantities directly into a searchable database.
</details>

<details>
<summary><b>📚 2. Academic & Multi-column Parsing</b></summary>
Handles complex layouts (multi-column text, annotations, footers) and structures them sequentially.
</details>

<details>
<summary><b>🏥 3. Medical Report Structuring</b></summary>
Parses unstructured legacy lab results and scanning logs into standard clinical reports.
</details>

<details>
<summary><b>📦 4. Logistics & Manifest Auditing</b></summary>
Converts raw warehouse logs, shipping slips, and packaging details into auditable cargo manifests.
</details>

<details>
<summary><b>🏛️ 5. Historical Archive Search</b></summary>
Processes old print archive scans, cleaning up syntax anomalies and archaic spelling via the local LLM.
</details>

---

## 🔮 Roadmap
- [ ] **Offline OCR Execution**: Fallback to local execution of Unlimited-OCR model if local CUDA device exists.
- [ ] **PII Redaction**: Auto-mask sensitive data (emails, credit cards, phones) before passing text to the LLM.
- [ ] **Custom JSON Schema**: Custom output schema constructor in the Streamlit UI.

---

## 🏷️ Keywords
`Unlimited-OCR`, `Ollama OCR`, `Local LLM OCR`, `Streamlit OCR`, `Baidu Unlimited OCR`, `Free Document Parsing`, `Python OCR Pipeline`, `Gradio Client OCR`
