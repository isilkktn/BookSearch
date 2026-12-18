import pandas as pd
from pathlib import Path
from collections import defaultdict
from preprocessing import tokenize


class BookSearchEngine:

    def __init__(self):
        data_path = Path(__file__).parent / "data" / "books.csv"
        self.books = pd.read_csv(data_path)

        self.weights = {
            "title": 0.4,
            "publisher": 0.3,
            "description": 0.2,
            "review": 0.1
        }

        self.index = defaultdict(lambda: defaultdict(set))
        self.build_index()

    def build_index(self):
        for _, book in self.books.iterrows():
            for field in self.weights:
                for word in tokenize(book[field]):
                    self.index[word][field].add(book["id"])

    def search(self, query, category=None,
               min_price=0, max_price=float("inf"),
               min_rating=0):

        words = set(tokenize(query))
        scores = defaultdict(float)

        for word in words:
            for field, weight in self.weights.items():
                for book_id in self.index[word][field]:
                    scores[book_id] += weight / len(words)

        results = []

        for _, book in self.books.iterrows():

            if category and book["category"] != category:
                continue

            if not min_price <= book["price"] <= max_price:
                continue

            if book["rating"] < min_rating:
                continue

            score = scores.get(book["id"], 0)

            if score > 0 or not words:
                result = book.to_dict()
                result["score"] = round(score, 4)
                results.append(result)

        return sorted(
            results,
            key=lambda book: book["score"],
            reverse=True
        )