# AI Image Generator

Generate AI images from text prompts using:

- Gemini 2.5 Flash
- LangChain
- Hugging Face FLUX.1 Schnell
- Streamlit

---

## Installation

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create `.env`

```env
GOOGLE_API_KEY=YOUR_API_KEY
HF_TOKEN=YOUR_HF_TOKEN
```

Run

```bash
streamlit run app.py
```

---

## Features

- Prompt Enhancement
- AI Image Generation
- Image Saving
- Download Button
- Modern UI