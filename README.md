# 📚 AI Book Assistant

An AI-powered Book Recommendation System built using Streamlit, Gemini API, ChromaDB, and Sentence Transformers.

## 🚀 Features

- 📖 Book Recommendations using Embeddings
- 🧠 Semantic Search with MiniLM
- 🗄️ ChromaDB Vector Database
- 🤖 Gemini AI Summaries
- 📝 Quiz Generation
- 🎴 Flashcard Generation
- 📚 Book Comparison
- 🗺️ Reading Roadmaps
- 😊 Mood-Based Recommendations
- ⚡ Tool Calling Architecture

---

## 🏗️ Project Architecture

User Query
↓
Tool Calling
↓
Embedding Search (MiniLM)
↓
ChromaDB Vector Database
↓
Book Retrieval
↓
Gemini / Python Tool
↓
Final Response

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Google Gemini API
- ChromaDB
- Sentence Transformers
- HuggingFace Embeddings

---

## 📂 Project Structure

```text
AI_Book_Assistant/
│
├── app.py
├── tools.py
├── rag.py
├── setup_db.py
├── books.json
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔍 How Embeddings Work

Book descriptions are converted into vectors using:

```python
sentence-transformers/all-MiniLM-L6-v2
```

Similar books are found using semantic similarity instead of keyword matching.

---

## 🗄️ Vector Database

ChromaDB stores all book embeddings.

When a user asks:

```text
Suggest books similar to Atomic Habits
```

The system:

1. Converts the query into an embedding
2. Searches ChromaDB
3. Retrieves the closest books
4. Returns recommendations

---

## ⚡ Tool Calling

The application automatically chooses a tool based on the user's request.

Examples:

| Query | Tool |
|---------|---------|
| Summarize Deep Work | Summary Tool |
| Quiz for Atomic Habits | Quiz Tool |
| Flashcards for Deep Work | Flashcard Tool |
| Compare Atomic Habits and Deep Work | Comparison Tool |
| Roadmap for AI | Roadmap Tool |

---

## ▶️ Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a .env file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Run:

```bash
streamlit run app.py
```

---

## 👨‍💻 Author

Pari Bansal

B.Tech CSE (AI & ML)

K.R. Mangalam University
