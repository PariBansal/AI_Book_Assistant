import json
import chromadb

from sentence_transformers import SentenceTransformer


class BookRAG:

    def __init__(self):

        # Embedding model
        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        # ChromaDB
        self.client = chromadb.PersistentClient(
            path="book_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="books"
        )

    def load_books(self):
        """
        Load books from books.json
        and store embeddings in ChromaDB.
        Run only once.
        """

        with open(
            "books.json",
            "r",
            encoding="utf-8"
        ) as file:

            books = json.load(file)

        existing = self.collection.count()

        if existing > 0:
            print("Books already loaded.")
            return

        for idx, book in enumerate(books):

            description = book["description"]

            embedding = self.model.encode(
                description
            ).tolist()

            self.collection.add(
                ids=[str(idx)],
                documents=[description],
                embeddings=[embedding],
                metadatas=[
                    {
                        "title": book["title"]
                    }
                ]
            )

        print("Books loaded successfully!")

    def search(
        self,
        query,
        n_results=5
    ):
        """
        Search similar books.
        """

        query_embedding = self.model.encode(
            query
        ).tolist()

        results = self.collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=n_results
        )

        return results

    def get_all_books(self):

        return self.collection.get()
