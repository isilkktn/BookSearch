from search_engine import BookSearchEngine

engine = BookSearchEngine()

results = engine.search("roman")

print("ARAMA SONUÇLARI")
print("-" * 40)

for book in results:
    print("Kitap:", book["title"])
    print("Yazar:", book["author"])
    print("Fiyat:", book["price"], "TL")
    print("Eşleşme skoru:", book["score"])
    print("-" * 40)