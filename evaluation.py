
import json
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from time import perf_counter
from search_engine import BookSearchEngine


BASE_DIR = Path(__file__).parent
RESULTS_DIR = BASE_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)


# Deneyde kullanilacak agirlik modelleri
MODELS = {
    "Model A": {
        "title": 0.40,
        "publisher": 0.30,
        "description": 0.20,
        "review": 0.10
    },
    "Model B": {
        "title": 0.60,
        "publisher": 0.15,
        "description": 0.15,
        "review": 0.10
    },
    "Model C": {
        "title": 0.20,
        "publisher": 0.15,
        "description": 0.50,
        "review": 0.15
    },
    "Model D": {
        "title": 0.25,
        "publisher": 0.25,
        "description": 0.25,
        "review": 0.25
    }
}


# Precision@K
def precision_at_k(retrieved, relevant, k):
    hits = len(set(retrieved[:k]) & relevant)
    return hits / k


# Recall
def recall(retrieved, relevant):
    if not relevant:
        return 0.0

    hits = len(set(retrieved) & relevant)
    return hits / len(relevant)


# Mean Reciprocal Rank icin sorgu skoru
def reciprocal_rank(retrieved, relevant):
    for rank, book_id in enumerate(retrieved, start=1):
        if book_id in relevant:
            return 1 / rank

    return 0.0


# Simule edilmis CTR@10
def estimated_ctr(retrieved, relevant, k=10):

    total_probability = 0.0

    for rank, book_id in enumerate(
        retrieved[:k], start=1
    ):
        examination = 1 / rank

        attractiveness = (
            0.8 if book_id in relevant else 0.05
        )

        total_probability += (
            examination * attractiveness
        )

    return total_probability / k


# Deneyleri calistir
def run_evaluation():

    query_path = (
        BASE_DIR / "experiments" / "queries.json"
    )

    with open(query_path, encoding="utf-8") as file:
        queries = json.load(file)

    records = []

    for model_name, weights in MODELS.items():

        print(f"\n{model_name} test ediliyor...")

        engine = BookSearchEngine(weights)

        valid_ids = set(engine.books["id"])

        for item in queries:

            query = item["query"]
            relevant = set(item["relevant_ids"])

            if not relevant.issubset(valid_ids):
                raise ValueError(
                    f"Gecersiz kitap ID: {query}"
                )

            # Arama suresini 10 tekrar ile olc
            durations = []

            for _ in range(10):

                start = perf_counter()

                results = engine.search(query)

                end = perf_counter()

                durations.append(
                    (end - start) * 1000
                )

            retrieved = [
                book["id"] for book in results
            ]

            records.append({
                "model": model_name,
                "query": query,
                "query_type": item["type"],
                "precision_at_5": precision_at_k(
                    retrieved, relevant, 5
                ),
                "precision_at_10": precision_at_k(
                    retrieved, relevant, 10
                ),
                "recall": recall(
                    retrieved, relevant
                ),
                "reciprocal_rank": reciprocal_rank(
                    retrieved, relevant
                ),
                "estimated_ctr": estimated_ctr(
                    retrieved, relevant
                ),
                "search_time_ms": (
                    sum(durations) / len(durations)
                ),
                "result_count": len(retrieved)
            })

    details = pd.DataFrame(records)

    metrics = [
        "precision_at_5",
        "precision_at_10",
        "recall",
        "reciprocal_rank",
        "estimated_ctr",
        "search_time_ms"
    ]

    summary = details.groupby("model")[metrics].mean()

    summary = summary.rename(
        columns={"reciprocal_rank": "mrr"}
    )

    details.to_csv(
        RESULTS_DIR / "detailed_results.csv",
        index=False,
        encoding="utf-8-sig"
    )

    summary.to_csv(
        RESULTS_DIR / "model_comparison.csv",
        encoding="utf-8-sig"
    )

    print("\nMODEL KARSILASTIRMA SONUCLARI")
    print("-" * 70)
    print(summary.round(4).to_string())

    create_charts(summary)


# Karsilastirma grafiklerini olustur
def create_charts(summary):

    chart_settings = {
        "precision_at_5": "Precision@5",
        "precision_at_10": "Precision@10",
        "recall": "Recall",
        "mrr": "Mean Reciprocal Rank",
        "estimated_ctr": "Estimated CTR@10",
        "search_time_ms": "Search Time (ms)"
    }

    colors = [
        "#795548",
        "#58796A",
        "#657D9B",
        "#B29464"
    ]

    for metric, title in chart_settings.items():

        fig, ax = plt.subplots(figsize=(8, 5))

        bars = ax.bar(
            summary.index,
            summary[metric],
            color=colors
        )

        ax.set_title(title + " Comparison")
        ax.set_xlabel("Models")
        ax.set_ylabel(title)

        ax.bar_label(
            bars,
            fmt="%.4f",
            padding=3
        )

        ax.set_ylim(
            0,
            max(summary[metric].max() * 1.2, 0.01)
        )

        ax.grid(
            axis="y",
            alpha=0.2
        )

        fig.tight_layout()

        fig.savefig(
            RESULTS_DIR / f"{metric}.png",
            dpi=200
        )

        plt.close(fig)

    print("\nGrafikler ve CSV dosyalari kaydedildi.")


if __name__ == "__main__":
    run_evaluation()
