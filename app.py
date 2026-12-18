import streamlit as st
from search_engine import BookSearchEngine

st.set_page_config(
    page_title="BookSearch",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

engine = BookSearchEngine()

st.markdown("""
<style>
.hero {
    background: linear-gradient(120deg, #E8D8C4, #F4EBE0);
    padding: 45px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 30px;
}
.hero h1 {
    font-family: Georgia, serif;
    font-size: 55px;
    color: #493326;
    margin: 0;
}
.hero p {
    color: #795C48;
    font-size: 18px;
}
.book-cover {
    background: linear-gradient(135deg, #967259, #493326);
    height: 230px;
    border-radius: 5px 15px 15px 5px;
    padding: 25px;
    color: white;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    box-shadow: 5px 6px 12px #00000020;
    margin-bottom: 15px;
}
.book-cover h3 {
    color: white;
    font-family: Georgia, serif;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <p>O K U  ·  K E Ş F E T  ·  İ L H A M  A L</p>
    <h1>BookSearch</h1>
    <p>Her kitap yeni bir dünyanın kapısıdır.</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("Kitabını keşfet")
st.sidebar.caption("Aramanı kişiselleştir.")

category = st.sidebar.selectbox(
    "Kategori",
    ["Tümü"] + sorted(
        engine.books["category"].unique().tolist()
    )
)

author = st.sidebar.selectbox(
    "Yazar",
    ["Tümü"] + sorted(
        engine.books["author"].unique().tolist()
    )
)

price_range = st.sidebar.slider(
    "Fiyat aralığı (TL)",
    0, 1000, (0, 1000)
)

min_rating = st.sidebar.slider(
    "Minimum puan",
    0.0, 5.0, 0.0, 0.1
)

st.sidebar.divider()
st.sidebar.metric(
    "Kütüphanedeki kitaplar",
    len(engine.books)
)

query = st.text_input(
    "Bir sonraki kitabını bul",
    placeholder="Kitap adı, yayınevi veya anahtar kelime..."
)

results = engine.search(
    query,
    category=None if category == "Tümü" else category,
    min_price=price_range[0],
    max_price=price_range[1],
    min_rating=min_rating
)

if author != "Tümü":
    results = [
        book for book in results
        if book["author"] == author
    ]

st.divider()

if query:
    st.subheader("Arama sonuçları")
else:
    st.subheader("Kitap koleksiyonunu keşfet")

st.caption(f"{len(results)} kitap listeleniyor.")

if not results:
    st.warning("Aramanıza uygun kitap bulunamadı.")

from html import escape

columns = st.columns(3)

for i, book in enumerate(results):
    with columns[i % 3]:
        with st.container(border=True):

            title = escape(str(book["title"]))
            writer = escape(str(book["author"]))

            st.markdown(f"""
            <div class="book-cover">
                <div>BOOKSEARCH</div>
                <h3>{title}</h3>
                <p>{writer}</p>
            </div>
            """, unsafe_allow_html=True)

            st.subheader(book["title"])
            st.caption(book["author"])
            st.caption(
                f"{book['publisher']} · {book['category']}"
            )

            st.write(f"⭐ {book['rating']}/5")
            st.markdown(f"### {book['price']} TL")

            st.write(book["description"])

            if query.strip():
                st.caption(
                    f"Eşleşme skoru: %{book['score'] * 100:.0f}"
                )
                st.progress(float(book["score"]))

            with st.expander("Okuyucu yorumu"):
                st.write(book["review"])

st.divider()

st.markdown("""
<div style="text-align:center; color:#795C48;">
    <h3>BookSearch</h3>
    <p>Akıllı Kitap Arama Motoru</p>
    <p>Her arama yeni bir hikâyenin başlangıcıdır.</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Fiyatlar, puanlar ve yorumlar temsili verilerdir."
)
