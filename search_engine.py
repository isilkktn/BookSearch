
import pandas as pd
from pathlib import Path
from collections import defaultdict
from preprocessing import tokenize


class BookSearchEngine:

    DEFAULT_WEIGHTS = {
        "title": 0.4,
        "publisher": 0.3,
        "description": 0.2,
        "review": 0.1
    }

    def __init__(self, weights=None):

        data_path = (
            Path(__file__).parent / "data" / "books.csv"
        )

        self.books = pd.read_csv(data_path)

        self.weights = (
            self.DEFAULT_WEIGHTS.copy()
            if weights is None
            else weights.copy()
        )

        self.validate_weights()

        self.index = defaultdict(
            lambda: defaultdict(set)
        )

        self.build_index()

    def validate_weights(self):

        if set(self.weights) != set(self.DEFAULT_WEIGHTS):
            raise ValueError("Gecersiz zone alanlari.")

        if any(
            weight < 0
            for weight in self.weights.values()
        ):
            raise ValueError("Agirliklar negatif olamaz.")

        if abs(sum(self.weights.values()) - 1.0) > 0.000001:
            raise ValueError("Agirliklarin toplami 1 olmalidir.")

    def build_index(self):

        self.index.clear()

        for _, book in self.books.iterrows():

            for field in self.weights:

                words = set(tokenize(book[field]))

                for word in words:

                    self.index[word][field].add(
                        book["id"]
                    )

    def search(
        self,
        query,
        category=None,
        min_price=0,
        max_price=float("inf"),
        min_rating=0
    ):

        words = set(tokenize(query))
        scores = defaultdict(float)

        # Weighted Zone Scoring
        for word in words:

            for field, weight in self.weights.items():

                matching_ids = (
                    self.index.get(word, {})
                    .get(field, set())
                )

                for book_id in matching_ids:

                    scores[book_id] += (
                        weight / len(words)
                    )

        results = []

        # Parametrik filtreleme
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

        # Skora gore siralama
        return sorted(
            results,
            key=lambda book: (-book["score"], book["id"])
        )
