import streamlit as st

st.set_page_config(page_title="NLP Multi-Task Web App", layout="centered")
st.title("🤖 NLP Pipeline Multi-Interface")

tab_text, tab_document = st.tabs(["Text Translator", "Document (PDF/Word) Translator"])

with tab_text:
    with open("interface.py", "r", encoding="utf-8") as f:
        code_text = f.read()
    exec(code_text)

with tab_document:
    with open("translate_pdf.py", "r", encoding="utf-8") as f:
        code_file = f.read()
    exec(code_file)