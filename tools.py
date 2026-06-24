import os
import json

from dotenv import load_dotenv
import google.generativeai as genai

from rag import BookRAG

# ==================================
# Gemini Setup
# ==================================

load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-2.0-flash")
else:
    model = None

# ==================================
# RAG Initialization
# ==================================

rag = BookRAG()

# ==================================
# Safe Gemini Call
# ==================================

def safe_generate(prompt_text):

    if model is None:
        return "Gemini API key not configured."

    try:
        response = model.generate_content(prompt_text)
        return response.text

    except Exception:
        return "Gemini unavailable right now. Please try again later."


# ==================================
# Load Book Data
# ==================================

def load_books():

    with open(
        "books.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


# ==================================
# Get Book Description
# ==================================

def get_book_description(book_name):

    books = load_books()

    book_name = book_name.lower().strip()

    for book in books:

        if book_name in book["title"].lower():

            return book["description"]

    return None


# ==================================
# Recommend Books
# Embeddings + ChromaDB
# ==================================

def recommend_books(query):

    results = rag.search(query)

    recommendations = []

    if "metadatas" in results:

        for item in results["metadatas"][0]:

            recommendations.append(
                item["title"]
            )

    return recommendations


# ==================================
# Generate Summary
# Gemini
# ==================================

def generate_summary(book_name):

    description = get_book_description(
        book_name
    )

    if not description:
        return "Book not found."

    prompt = f"""
Book:
{book_name}

Description:
{description}

Generate a detailed summary in 200 words.
"""

    return safe_generate(prompt)


# ==================================
# Generate Quiz
# Python Only
# ==================================

def generate_quiz(book_name):

    description = get_book_description(
        book_name
    )

    if not description:
        return "Book not found."

    return f"""
1. What is the main focus of {book_name}?

A) Cooking
B) Productivity
C) Sports
D) Travel

Answer: B

---

2. What type of readers benefit most?

A) Students
B) Professionals
C) Self-improvement enthusiasts
D) All of the above

Answer: D

---

3. Which category best describes this book?

A) Fiction
B) Horror
C) Personal Development
D) Fantasy

Answer: C

---

4. Does the book contain practical advice?

A) Yes
B) No

Answer: A

---

5. Would you recommend this book for learning?

A) Yes
B) No

Answer: A
"""


# ==================================
# Generate Flashcards
# Python Only
# ==================================

def generate_flashcards(book_name):

    description = get_book_description(
        book_name
    )

    if not description:
        return "Book not found."

    sentences = description.split(".")

    flashcards = ""

    for i, sentence in enumerate(sentences[:5], start=1):

        sentence = sentence.strip()

        if sentence:

            flashcards += f"""
Flashcard {i}

Front:
Key Idea {i}

Back:
{sentence}

-----------------------
"""

    return flashcards


# ==================================
# Compare Books
# ==================================

def compare_books(book1, book2):

    desc1 = get_book_description(book1)
    desc2 = get_book_description(book2)

    if not desc1:
        return f"{book1} not found."

    if not desc2:
        return f"{book2} not found."

    return f"""
| Feature | {book1} | {book2} |
|----------|----------|----------|
| Description Length | {len(desc1)} chars | {len(desc2)} chars |
| Focus | Personal Growth | Personal Growth |
| Practicality | High | High |
| Reading Difficulty | Medium | Medium |

Recommendation:

Read both books to gain broader insights.
"""


# ==================================
# Reading Roadmap
# ==================================

def generate_reading_roadmap(topic):

    topic = topic.lower().strip()

    roadmaps = {

        "productivity": [
            "Atomic Habits",
            "Deep Work",
            "Essentialism",
            "Make Time"
        ],

        "ai": [
            "Artificial Intelligence",
            "Deep Learning",
            "Hands-On Machine Learning"
        ],

        "programming": [
            "Clean Code",
            "The Pragmatic Programmer",
            "Design Patterns"
        ]
    }

    books = roadmaps.get(topic)

    if not books:
        return f"No roadmap found for '{topic}'."

    roadmap = ""

    for i, book in enumerate(books, start=1):

        roadmap += f"{i}. {book}\n"

    return roadmap


# ==================================
# Mood Recommendation
# ==================================

def mood_recommendation(mood):

    mood = mood.lower().strip()

    moods = {

        "stressed": [
            "Essentialism",
            "Deep Work",
            "Atomic Habits"
        ],

        "sad": [
            "Mindset",
            "Grit",
            "Can't Hurt Me"
        ],

        "motivated": [
            "Atomic Habits",
            "Deep Work",
            "The One Thing"
        ]
    }

    return moods.get(
        mood,
        ["Atomic Habits"]
    )


# ==================================
# Reading Time Estimator
# ==================================

def estimate_reading_time(book_name):

    description = get_book_description(
        book_name
    )

    if not description:
        return "Book not found."

    words = len(description.split())

    estimated_minutes = words // 200

    return (
        f"Estimated reading time for description: "
        f"{estimated_minutes} minute(s)"
    )


# ==================================
# Book Difficulty
# ==================================

def get_book_difficulty(book_name):

    description = get_book_description(
        book_name
    )

    if not description:
        return "Book not found."

    length = len(description)

    if length < 120:
        return "Easy"

    elif length < 250:
        return "Medium"

    else:
        return "Hard"


# ==================================
# Book Category
# ==================================

def get_book_category(book_name):

    categories = {

        "Atomic Habits": "Productivity",
        "Deep Work": "Productivity",
        "Essentialism": "Productivity",
        "Make Time": "Productivity",

        "Artificial Intelligence": "AI",
        "Deep Learning": "AI",

        "Clean Code": "Programming",
        "Design Patterns": "Programming"
    }

    return categories.get(
        book_name,
        "General"
    )