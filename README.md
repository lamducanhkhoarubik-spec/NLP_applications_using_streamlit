# 🧠 NLP Applications using Streamlit

A lightweight NLP web app built with **Streamlit** as part of the **AI Vietnam All-in-One Course 2026 (AIO2026)** — Project 1.1.

The app features two core NLP tools in a clean tabbed interface:
- **Text Translation** — auto-detect the input language and translate to your target language
- **Spell Checker** — detect and fix spelling errors across 10 supported languages

---

## ✨ Features

| Tab | What it does |
|-----|-------------|
| 🌐 Translate | Auto-detects source language → translates via Google Translate API |
| ✏️ Spell Check | Detects language → fixes typos using `pyspellchecker` |

**Supported spell-check languages:** `ar`, `de`, `en`, `es`, `eu`, `fr`, `lv`, `nl`, `pt`, `ru`

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/lamducanhkhoarubik-spec/NLP_applications_using_streamlit.git

```

### 2. Install dependencies

```bash
pip install streamlit langdetect pyspellchecker nltk langcodes deep-translator
```

### 3. Run the app

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`.

---

## 📁 Project Structure

```
NLP_streamlit/
├── app_main.py         # Entry point — Streamlit app runner
├── core.py             # Core NLP logic (language detection, translation, spell check)
├── func.py             # Helper/utility functions
├── interface.py        # Streamlit UI components and layout
├── translate_pdf.py    # PDF translation feature
├── requirements.txt    # Python dependencies
└── README.md
```

---

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io/) — UI framework
- [deep-translator](https://github.com/nidhaloff/deep-translator) — Google Translate wrapper
- [langdetect](https://github.com/Mimino666/langdetect) — Language detection
- [pyspellchecker](https://github.com/barrust/pyspellchecker) — Spell checking
- [NLTK](https://www.nltk.org/) — Tokenization (`wordpunct_tokenize`, `TreebankWordDetokenizer`)
- [langcodes](https://github.com/rspeer/langcodes) — Human-readable language names

---
```pip install -r requirements.txt```

## ⚠️ Notes

- Translation requires an internet connection (calls Google Translate under the hood).
- Vietnamese spell-checking is **not supported** by `pyspellchecker`. Consider `underthesea` for Vietnamese NLP tasks.
- Tested on Python ≥ 3.10.

---

## 📄 License

This project is for educational purposes as part of AIO2026.
