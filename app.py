import os, re, ollama, streamlit as st
from PIL import Image, ImageDraw
from gradio_client import Client, handle_file

# Define the fast Ollama model to use
OLLAMA_MODEL = "llama3.2:1b"

# 1. Generate sample image
def make_sample():
    img = Image.new("RGB", (400, 480), color="white")
    draw = ImageDraw.Draw(img)
    lines = [
        "COFFEE HOUSE", "Date: 2026-06-25 10:15 AM", "Receipt #: 987654", "Server: Alex",
        "-----------------------------", "1x Espresso       $3.50", "1x Muffin         $4.00",
        "1x Avocado Toast  $8.50", "-----------------------------", "Subtotal:        $16.00",
        "Tax (8%):         $1.28", "TOTAL:           $17.28", "-----------------------------",
        "THANK YOU FOR YOUR VISIT!"
    ]
    for i, line in enumerate(lines):
        draw.text((30, 20 + i * 25), line, fill="black")
    img.save("sample_receipt.png")

# 2. Run OCR via Gradio Client
def run_ocr(img_path):
    try:
        client = Client("akhaliq/Unlimited-OCR")
        res = client.predict(handle_file(img_path), "gundam", "document parsing.", api_name="/run_ocr")
        return res["text"] if isinstance(res, dict) else str(res)
    except Exception as e:
        return f"OCR Failed: {e}"

# 3. Query local Ollama
def run_ollama(text):
    try:
        prompt = f"Convert the receipt OCR text into a clean Markdown table:\n\n{text}"
        res = ollama.chat(
            model=OLLAMA_MODEL,
            messages=[
                {"role": "system", "content": "Directly output the final response in markdown. No <think> blocks or thoughts allowed."},
                {"role": "user", "content": prompt}
            ],
            options={"temperature": 0.0}
        )
        content = res.message.content
        return re.sub(r'<think>.*?</think>', '', content, flags=re.DOTALL).strip()
    except Exception as e:
        return f"Ollama Error: {e}"

# 4. Streamlit UI
st.set_page_config(page_title="Unlimited OCR Works", page_icon="🔍", layout="wide")
st.markdown("<h2 style='color:#ff8a00;'>🔍 Unlimited OCR Works MVP</h2>", unsafe_allow_html=True)

if not os.path.exists("sample_receipt.png"):
    make_sample()

col1, col2 = st.columns(2)
with col1:
    st.image("sample_receipt.png", caption="Sample Receipt", width=300)
    run_live = st.checkbox("Run Live Baidu OCR (Requires HF Space Quota)", value=False)
    btn = st.button("Process Document")

with col2:
    if btn:
        with st.spinner("Processing..."):
            ocr_text = run_ocr("sample_receipt.png") 
            st.subheader("1. Raw OCR Text")
            st.text_area("OCR Result", ocr_text, height=150)
            
            structured = run_ollama(ocr_text)
            st.subheader(f"2. Structured Output ({OLLAMA_MODEL})")
            st.markdown(structured)
            
            # Save results automatically to output.md
            with open("output.md", "w", encoding="utf-8") as f:
                f.write(f"# Unlimited OCR Works - Pipeline Output\n\n")
                f.write(f"This document was generated automatically by the pipeline on a mock receipt.\n\n")
                f.write(f"## Raw OCR Transcript (Baidu Unlimited-OCR)\n\n")
                f.write(f"```text\n{ocr_text}\n```\n\n")
                f.write(f"## Structuring Post-Processor (Local Ollama: {OLLAMA_MODEL})\n\n")
                f.write(f"{structured}\n")
            st.info("Output saved to `output.md`")
