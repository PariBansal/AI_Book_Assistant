import streamlit as st

m1,m2,m3,m4 = st.columns(4)

m1.metric("Books", "100+")
m2.metric("Tools", "7")
m3.metric("Embedding Model", "MiniLM")
m4.metric("Vector DB", "ChromaDB")

st.set_page_config(
    page_title="📚 AI Book Assistant",
    page_icon="📚",
    layout="wide"
)


st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.stButton>button {
    width: 100%;
    height: 3em;
    border-radius: 12px;
    font-weight: bold;
}

.feature-card {
    padding:20px;
    border-radius:15px;
    background:#111827;
    border:1px solid #374151;
}

.big-title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
}

.subtitle {
    text-align:center;
    color:gray;
    font-size:18px;
}

</style>
""", unsafe_allow_html=True)

from tools import (
    recommend_books,
    generate_summary,
    generate_quiz,
    generate_flashcards,
    compare_books,
    generate_reading_roadmap,
    mood_recommendation
)

st.set_page_config(
    page_title="AI Book Assistant",
    page_icon="📚",
    layout="wide"
)

col1,col2,col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
    <h4>📖 Recommendations</h4>
    Find books using semantic search.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
    <h4>🧠 Flashcards</h4>
    Generate learning flashcards.
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
    <h4>📝 Quiz Generator</h4>
    Create quizzes instantly.
    </div>
    """, unsafe_allow_html=True)


st.markdown("""
<h1 style='text-align:center;'>
📚 AI Book Assistant
</h1>

<p style='text-align:center;color:gray;'>
Powered by Embeddings • ChromaDB • Tool Calling • Gemini
</p>
""", unsafe_allow_html=True)

st.divider()

with st.expander("💡 Example Queries", expanded=True):

    st.code("""
Suggest books similar to Atomic Habits

Summarize Deep Work

Generate quiz for Atomic Habits

Create flashcards for Deep Work

Compare Atomic Habits and Deep Work

Roadmap for Productivity

I feel stressed
""")
    
with st.sidebar:

    st.title("📚 AI Assistant")

    st.success("✅ Embeddings")

    st.success("✅ ChromaDB")

    st.success("✅ Tool Calling")

    st.success("✅ Gemini")

    st.divider()

    st.write("Built using:")
    st.write("• Streamlit")
    st.write("• ChromaDB")
    st.write("• Sentence Transformers")
    st.write("• Gemini")

user_query = st.text_area(
    "Enter your request",
    height=120
)

st.divider()

st.caption("""
Built by Pari Bansal

B.Tech CSE (AI & ML)

Uses:
• Streamlit
• ChromaDB
• Sentence Transformers
• Gemini API
• Tool Calling
""")

if st.button("Submit", use_container_width=True):

    if not user_query.strip():
        st.warning("Please enter a request.")
        st.stop()

    query = user_query.lower()

    with st.spinner("Thinking..."):

        try:

            # ==========================
            # BOOK RECOMMENDATIONS
            # ==========================
            if "similar" in query or "recommend" in query:

                result = recommend_books(user_query)

                st.subheader("📖 Recommended Books")

                for book in result:
                    st.write(f"📚 {book}")

            # ==========================
            # SUMMARY
            # ==========================
            elif "summary" in query or "summarize" in query:

                book_name = (
                    user_query.lower()
                    .replace("summarize", "")
                    .replace("summary", "")
                    .replace("of", "")
                    .strip()
                    .title()
                )

                result = generate_summary(book_name)

                st.subheader("📄 Book Summary")
                st.info(result)

            # ==========================
            # QUIZ
            # ==========================
            elif "quiz" in query:

                book_name = (
                    user_query.lower()
                    .replace("generate quiz for", "")
                    .replace("quiz for", "")
                    .replace("quiz", "")
                    .strip()
                    .title()
                )

                result = generate_quiz(book_name)

                st.subheader("📝 Quiz")
                st.info(result)

            # ==========================
            # FLASHCARDS
            # ==========================
            elif "flashcard" in query:

                book_name = (
                    user_query.lower()
                    .replace("create flashcards for", "")
                    .replace("generate flashcards for", "")
                    .replace("flashcards for", "")
                    .replace("flashcards", "")
                    .strip()
                    .title()
                )

                result = generate_flashcards(book_name)

                st.subheader("🃏 Flashcards")
                st.info(result)

            # ==========================
            # COMPARE BOOKS
            # ==========================
            elif "compare" in query:

                try:

                    clean_query = (
                        user_query
                        .replace("Compare", "")
                        .replace("compare", "")
                        .strip()
                    )

                    books = clean_query.split(" and ")

                    book1 = books[0].strip()
                    book2 = books[1].strip()

                    result = compare_books(
                        book1,
                        book2
                    )

    
                    st.markdown(result)

                except Exception as e:

                    st.error(
                        f"Use format:\nCompare Atomic Habits and Deep Work\n\n{e}"
                    )

            # ==========================
            # READING ROADMAP
            # ==========================
            elif "roadmap" in query:

                topic = (
                    user_query
                    .replace("Roadmap for", "")
                    .replace("roadmap for", "")
                    .replace("Roadmap", "")
                    .replace("roadmap", "")
                    .strip()
                )

                result = generate_reading_roadmap(topic)

                st.subheader("🗺️ Reading Roadmap")
                st.markdown(result)

            # ==========================
            # MOOD RECOMMENDATION
            # ==========================
            elif "feel" in query:

                mood = (
                    user_query.lower()
                    .replace("i feel", "")
                    .strip()
                )

                result = mood_recommendation(mood)

                st.subheader("😊 Mood Based Recommendations")

                for book in result:
                    st.write(f"📚 {book}")

            # ==========================
            # UNKNOWN QUERY
            # ==========================
            else:

                st.error(
                    "Couldn't determine which tool to use."
                )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

st.divider()

st.caption(
    "Built with Streamlit + Gemini + ChromaDB + Embeddings"
)