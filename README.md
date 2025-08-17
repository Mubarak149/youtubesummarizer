
# 🎥 YouTube Video Summarizer & Chatbot

A Django web app that allows users to:

* Paste a YouTube video link
* Automatically fetch the transcript
* Generate a **concise summary** using LLMs
* Interactively **ask questions** about the video content in a chatbot interface

Powered by **LangChain**, **Groq LLMs**, **JinaAI Embeddings**, and **ChromaDB** for retrieval-augmented generation (RAG).

---

## ✨ Features

* 🔗 Paste any YouTube video link and extract transcript
* 📄 Summarize video transcripts into bullet points
* 💬 Ask follow-up questions with a chatbot UI
* ⚡ Uses **Groq’s Llama 3** for fast inference
* 📚 Uses **ChromaDB** as vector storage for transcript chunks
* 🧠 Embedding support via **JinaAI** (or HuggingFace)
* 🎨 Clean Bootstrap + HTMX frontend with spinners & chat bubbles

---

## 🛠️ Tech Stack

* **Backend:** Django, LangChain
* **Frontend:** Bootstrap 5, HTMX, Vanilla JS
* **Database:** ChromaDB (vector store)
* **LLM:** Groq (Llama 3)
* **Embeddings:** JinaAI Embeddings / HuggingFace
* **APIs:** YouTube Transcript API

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the repo

```bash
git clone https://github.com/yourusername/youtubesummarizer.git
cd youtubesummarizer
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Add environment variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
JINA_API_KEY=your_jina_api_key_here
```

Load it in Django (`settings.py` or early in views):

```python
from dotenv import load_dotenv
load_dotenv()
```

### 5️⃣ Run migrations

```bash
python manage.py migrate
```

### 6️⃣ Start the server

```bash
python manage.py runserver
```

---

## 🚀 Usage

1. Open **[http://127.0.0.1:8000](http://127.0.0.1:8000)** in your browser
2. Paste a YouTube video link and click **Get Summary**
3. Read the AI-generated summary
4. Ask follow-up questions in the chat interface

---

## 📸 Demo UI

* 🎥 Enter YouTube link → ✅ Summary in bullet points
* 💬 Interactive Q\&A chatbot about the video

*(Insert screenshots/gifs here once you capture them)*

---

## 🔒 Security Notes

* **Do not commit API keys** to GitHub (use `.env`).
* If you accidentally commit keys, rotate them immediately.
* GitHub push protection will block exposed secrets.

---

## 📌 Roadmap

* [ ] Support multiple video sessions per user
* [ ] Store past summaries in DB
* [ ] Deploy on Render/Vercel/Heroku
* [ ] Multi-language transcript summarization

---
