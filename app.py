
import streamlit as st
from pathlib import Path
from html import escape
from math import ceil
from search_engine import BookSearchEngine

st.set_page_config(
    page_title="BookSearch",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_resource
def load_engine():
    return BookSearchEngine()

engine = load_engine()

# Tasarım
st.markdown("""
<style>
.stApp {
    background-color: #FAF7F2;
}
.book-cover {
    height: 240px;
    border-radius: 5px 15px 15px 5px;
    padding: 18px;
    color: #FFF5E5;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    box-shadow: 5px 6px 12px #00000020;
    margin-bottom: 15px;
}
.book-frame {
    border: 1px solid #ffffff70;
    border-radius: 4px;
    padding: 18px 10px;
    width: 100%;
}
.book-cover h3 {
    color: #FFF5E5;
    font-family: Georgia, serif;
}
.book-category {
    font-size: 11px;
    letter-spacing: 3px;
}
.slogan {
    text-align: center;
    color: #795C48;
    font-family: Georgia, serif;
    font-style: italic;
    font-size: 20px;
    padding: 15px;
}
</style>
""", unsafe_allow_html=True)

# Ana sayfa görseli
banner_path = Path(__file__).parent / "assets" / "banner.png"

if banner_path.exists():
    st.image(str(banner_path), use_container_width=True)
else:
    st.title("📖 BookSearch")

st.markdown("""
<div class="slogan">
    Her kitap yeni bir dünyanın kapısıdır.
</div>
""", unsafe_allow_html=True)

# Kategori renkleri
category_colors = {
    "Roman": "#795548",
    "Psikoloji": "#596B54",
    "Distopya": "#394B63",
    "Çocuk": "#B58B51",
    "Macera": "#93603D",
    "Fantastik": "#655176",
    "Bilim Kurgu": "#355E70",
    "Polisiye": "#414141",
    "Tarih": "#876B42",
    "Felsefe": "#53665D",
    "Kişisel Gelişim": "#8B7965",
    "Romantik": "#995E69",
    "Klasik": "#685244"
}

# Sayfalama ve filtre durumları
def reset_page():
    st.session_state.page = 1

def reset_filters():
    st.session_state.category = "Tümü"
    st.session_state.author = "Tümü"
    st.session_state.price = (0, 1000)
    st.session_state.rating = 0.0
    st.session_state.query = ""
    st.session_state.sort = "Eşleşme skoru"
    st.session_state.page = 1

if "page" not in st.session_state:
    st.session_state.page = 1

# Sol filtre paneli
st.sidebar.title("Kitabını keşfet")
st.sidebar.caption("Aramanı kişiselleştir.")

category = st.sidebar.selectbox(
    "Kategori",
    ["Tümü"] + sorted(
        engine.books["category"].unique().tolist()
    ),
    key="category",
    on_change=reset_page
)

author = st.sidebar.selectbox(
    "Yazar",
    ["Tümü"] + sorted(
        engine.books["author"].unique().tolist()
    ),
    key="author",
    on_change=reset_page
)

price_range = st.sidebar.slider(
    "Fiyat aralığı (TL)",
    0, 1000, (0, 1000),
    key="price",
    on_change=reset_page
)

min_rating = st.sidebar.slider(
    "Minimum puan",
    0.0, 5.0, 0.0, 0.1,
    key="rating",
    on_change=reset_page
)

st.sidebar.button(
    "Filtreleri temizle",
    on_click=reset_filters,
    use_container_width=True
)

st.sidebar.divider()

st.sidebar.metric(
    "Kütüphanedeki kitaplar",
    len(engine.books)
)

st.sidebar.metric(
    "Kategori sayısı",
    engine.books["category"].nunique()
)

# Arama alanı
query = st.text_input(
    "Bir sonraki kitabını bul",
    placeholder="Kitap adı, yayınevi veya anahtar kelime...",
    key="query",
    on_change=reset_page
)

sort_option = st.selectbox(
    "Sonuçları sırala",
    [
        "Eşleşme skoru",
        "En düşük fiyat",
        "En yüksek fiyat",
        "En yüksek puan",
        "Kitap adı"
    ],
    key="sort",
    on_change=reset_page
)

# Arama motoru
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

# Sıralama
if sort_option == "En düşük fiyat":
    results.sort(key=lambda book: book["price"])

elif sort_option == "En yüksek fiyat":
    results.sort(
        key=lambda book: book["price"],
        reverse=True
    )

elif sort_option == "En yüksek puan":
    results.sort(
        key=lambda book: book["rating"],
        reverse=True
    )

elif sort_option == "Kitap adı":
    results.sort(key=lambda book: book["title"])

# Sonuç başlığı
st.divider()

if query.strip():
    st.subheader("Arama sonuçları")
else:
    st.subheader("Kitap koleksiyonunu keşfet")

st.caption(f"{len(results)} kitap bulundu.")

# Sayfalama
books_per_page = 12
total_pages = max(
    1, ceil(len(results) / books_per_page)
)

st.session_state.page = min(
    st.session_state.page,
    total_pages
)

start = (
    st.session_state.page - 1
) * books_per_page

end = start + books_per_page

visible_books = results[start:end]

# Kitap kartları
if not results:
    st.warning(
        "Aramanıza uygun kitap bulunamadı."
    )

for row_start in range(0, len(visible_books), 3):

    columns = st.columns(3)

    row_books = visible_books[
        row_start:row_start + 3
    ]

    for column, book in zip(columns, row_books):

        with column:
            with st.container(border=True):

                title = escape(str(book["title"]))
                writer = escape(str(book["author"]))
                book_category = escape(
                    str(book["category"])
                )

                color = category_colors.get(
                    book["category"], "#795548"
                )

                st.markdown(f"""
                <div class="book-cover"
                     style="background:
                     linear-gradient(
                         135deg, {color}, #382C24
                     );">
                    <div class="book-frame">
                        <div class="book-category">
                            {book_category}
                        </div>
                        <p>❦</p>
                        <h3>{title}</h3>
                        <p>{writer}</p>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.subheader(book["title"])
                st.caption(book["author"])

                st.caption(
                    f"{book['publisher']} · "
                    f"{book['category']}"
                )

                st.write(f"⭐ {book['rating']}/5")

                st.markdown(
                    f"### {book['price']} TL"
                )

                st.write(book["description"])

                if query.strip():
                    score = float(book["score"])

                    st.caption(
                        f"Eşleşme skoru: "
                        f"%{score * 100:.0f}"
                    )

                    st.progress(
                        min(1.0, max(0.0, score))
                    )

                with st.expander("Okuyucu yorumu"):
                    st.write(book["review"])

# Sayfa geçişleri
if results:

    st.divider()

    previous, center, following = st.columns(
        [1, 2, 1]
    )

    with previous:
        if st.button(
            "← Önceki",
            disabled=st.session_state.page == 1,
            use_container_width=True
        ):
            st.session_state.page -= 1
            st.rerun()

    with center:
        st.markdown(
            f"<div style='text-align:center;'>"
            f"Sayfa {st.session_state.page} "
            f"/ {total_pages}</div>",
            unsafe_allow_html=True
        )

    with following:
        if st.button(
            "Sonraki →",
            disabled=(
                st.session_state.page == total_pages
            ),
            use_container_width=True
        ):
            st.session_state.page += 1
            st.rerun()

# Alt bilgi
st.divider()

st.markdown("""
<div style="text-align:center; color:#795C48;">
    <h3>BookSearch</h3>
    <p>Akıllı Kitap Arama Motoru</p>
    <p>Her arama yeni bir hikâyenin başlangıcıdır.</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    "Fiyatlar, puanlar ve yorumlar temsilidir. "
    "Yayınevi bilgileri doğrulanmamış olabilir. "
    "Kapak tasarımları temsilidir ve "
    "ana sayfa görseli yapay zekâ ile üretilmiştir."
)
