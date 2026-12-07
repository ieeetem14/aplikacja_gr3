import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse
import random

st.set_page_config(page_title="Świąteczna Kartka", page_icon="🎄", layout="centered")

st.title("Interaktywna Kartka Świąteczna z Mikołajem")
st.write("Dostosuj swoją kartkę świąteczną za pomocą panelu bocznego!")

# --- Panel boczny z ustawieniami ---
st.sidebar.header("Ustawienia Kartki")

# 1. Liczba płatków śniegu
liczba_platkow = st.sidebar.slider("Liczba płatków śniegu", min_value=10, max_value=300, value=120, step=10)

# 2. Kolor skóry Mikołaja
kolor_skory = st.sidebar.color_picker("Kolor skóry Mikołaja", "#F5CBA7")

# 3. Kolor stroju i czapki
kolor_czapki = st.sidebar.color_picker("Kolor czapki i stroju", "#D62828")

# 4. Kształt czapki
ksztalt_czapki = st.sidebar.selectbox(
    "Kształt czapki",
    ["Klasyczna", "Wysoka / Szpiczasta", "Zakrzywiona w bok"]
)

# 5. Dostosowanie włosów i brody
st.sidebar.subheader("Włosy i Broda")
styl_wlosow = st.sidebar.checkbox("Dodaj bujne włosy z boku głowy", value=True)
dlugosc_brody = st.sidebar.slider("Długość brody", min_value=1.0, max_value=3.0, value=1.8, step=0.1)

# 6. Dostosowanie worka
st.sidebar.subheader("Ustawienia Worka")
kolor_worka = st.sidebar.color_picker("Kolor głównego worka", "#8B4513")
rozmiar_worka = st.sidebar.slider("Rozmiar worka", min_value=0.5, max_value=2.0, value=1.0, step=0.1)

# 7. Grzeczność studentów i liczba prezentów
st.sidebar.subheader("Prezenty i Grzeczność")
czy_grzeczni = st.sidebar.radio(
    "Czy studenci byli grzeczni w tym roku?",
    ("Tak, bardzo!", "Niezbyt...")
)

if czy_grzeczni == "Tak, bardzo!":
    liczba_prezentow = st.sidebar.slider("Liczba prezentów obok worka", min_value=0, max_value=10, value=5, step=1)
else:
    st.sidebar.warning("Brak prezentów dla niegrzecznych! 😭")
    liczba_prezentow = 0

# Przygotowanie obszaru rysowania
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect('equal')
ax.set_facecolor('#183153')

# Zmienne określające kolory stałe
bialy = 'white'
czarny = '#222222'
zloty = '#FFD700'

# Funkcja rysująca koło
def rysuj_kolo(x, y, promien, kolor):
    ax.add_patch(Circle((x, y), promien, color=kolor))

# Funkcja rysująca prostokąt
def rysuj_prostokat(x, y, szerokosc, wysokosc, kolor):
    ax.add_patch(Rectangle((x, y), szerokosc, wysokosc, color=kolor))

# Pętla rysująca płatki śniegu
random.seed(42)
for i in range(liczba_platkow):
    x = random.uniform(0, 10)
    y = random.uniform(0, 10)
    promien = 0.05 if i % 2 == 0 else 0.025
    rysuj_kolo(x, y, promien, bialy)

# Śnieg na ziemi
rysuj_prostokat(0, 0, 10, 1.2, bialy)

# --- Worek prezentów i dynamiczne prezenty ---
if czy_grzeczni == "Tak, bardzo!":
    worek_width = 2.8 * rozmiar_worka
    worek_height = 3.5 * rozmiar_worka
    ax.add_patch(Ellipse((7.4, 3.8), worek_width, worek_height, color=kolor_worka))
    rysuj_prostokat(7.0, 5.2, 0.8, 0.4, zloty)
else:
    ax.add_patch(Ellipse((7.4, 2.5), 1.4, 1.8, color='#707B7C'))
    rysuj_prostokat(7.1, 3.2, 0.6, 0.2, '#566573')

# Rysowanie określonej liczby prezentów obok worka
kolory_prezentow = ['#2A9D8F', '#E76F51', '#F4A261', '#E9C46A', '#9B5DE5', '#3A86FF', '#FF006E']
for i in range(liczba_prezentow):
    px = 5.6 + (i * 0.55)
    py = 1.2
    if i >= 5:
        px = 5.6 + ((i - 5) * 0.55) + 0.25
        py = 1.7
    kolor_p = kolory_prezentow[i % len(kolory_prezentow)]
    rysuj_prostokat(px, py, 0.45, 0.45, kolor_p) # Pudełko
    rysuj_prostokat(px + 0.20, py, 0.05, 0.45, zloty) # Wstążka pionowa
    rysuj_prostokat(px, py + 0.20, 0.45, 0.05, zloty) # Wstążka pozioma

# Buty
rysuj_prostokat(3.5, 1.2, 1.3, 0.7, czarny)
rysuj_prostokat(5.2, 1.2, 1.3, 0.7, czarny)

# Nogi
rysuj_prostokat(3.8, 1.8, 0.9, 1.5, kolor_czapki)
rysuj_prostokat(5.3, 1.8, 0.9, 1.5, kolor_czapki)

# Czerwony/Wybrany strój Mikołaja
ax.add_patch(Ellipse((5, 4), 3.6, 4.0, color=kolor_czapki))

# Ręce
ax.add_patch(Ellipse((3.2, 4.3), 0.9, 2.4, angle=-25, color=kolor_czapki))
ax.add_patch(Ellipse((6.8, 4.3), 0.9, 2.4, angle=25, color=kolor_czapki))

# Rękawiczki
rysuj_kolo(2.8, 3.4, 0.4, czarny)
rysuj_kolo(7.2, 3.4, 0.4, czarny)

# Białe wykończenie stroju
rysuj_prostokat(3.7, 2.5, 2.6, 0.3, bialy)
rysuj_prostokat(4.8, 3.8, 0.4, 1.8, bialy)

# Pasek
rysuj_prostokat(3.3, 3.5, 3.4, 0.5, czarny)

# Klamra paska
rysuj_prostokat(4.6, 3.4, 0.8, 0.7, zloty)
rysuj_prostokat(4.8, 3.55, 0.4, 0.4, czarny)

# Opcjonalne Włosy (z boku głowy)
if styl_wlosow:
    rysuj_kolo(3.8, 6.7, 0.4, bialy)
    rysuj_kolo(6.2, 6.7, 0.4, bialy)

# Głowa
rysuj_kolo(5, 6.6, 1.15, kolor_skory)

# --- NOWA, ŁADNIEJSZA I BARDZIEJ PUSZYSTA BRODA ---
# Główny, puszysty kształt brody schodzący w szpic
broda_y_dol = 6.6 - dlugosc_brody
punkty_brody = [
    (3.9, 6.4), (4.2, 6.5), (4.5, 6.5), (5.0, broda_y_dol), 
    (5.5, 6.5), (5.8, 6.5), (6.1, 6.4), (5.0, broda_y_dol - 0.2)
]
ax.add_patch(Polygon(punkty_brody, color=bialy))

# Dodatkowe, okrągłe obłoczki na krawędzi brody, by nadać jej puszystości
rysuj_kolo(4.1, 6.2, 0.35, bialy)
rysuj_kolo(5.9, 6.2, 0.35, bialy)
rysuj_kolo(4.5, 5.8, 0.4, bialy)
rysuj_kolo(5.5, 5.8, 0.4, bialy)
rysuj_kolo(5.0, 6.6 - (dlugosc_brody * 0.8), 0.45, bialy)

# Oczy
rysuj_kolo(4.6, 6.8, 0.10, czarny)
rysuj_kolo(5.4, 6.8, 0.10, czarny)

# Policzki
rysuj_kolo(4.15, 6.5, 0.17, '#F08080')
rysuj_kolo(5.85, 6.5, 0.17, '#F08080')

# Nos
rysuj_kolo(5, 6.5, 0.20, '#E59866')

# Uśmiech
ax.plot([4.7, 5, 5.3], [6.15, 6.05, 6.15], color=czarny, linewidth=2)

# --- Dynamiczny kształt i kolor czapki ---
pompon_x, pompon_y = 6.2, 8.3

if ksztalt_czapki == "Klasyczna":
    punkty_czapki = [(3.8, 7.3), (4.7, 9.0), (6.2, 8.3), (6.1, 7.3)]
    pompon_x, pompon_y = 6.2, 8.3
elif ksztalt_czapki == "Wysoka / Szpiczasta":
    punkty_czapki = [(3.8, 7.3), (5.0, 9.7), (6.1, 7.3)]
    pompon_x, pompon_y = 5.0, 9.75
else: # Zakrzywiona w bok
    punkty_czapki = [(3.8, 7.3), (4.5, 8.8), (3.0, 8.2), (3.2, 7.4), (6.1, 7.3)]
    pompon_x, pompon_y = 2.9, 8.2

czapka = Polygon(punkty_czapki, color=kolor_czapki)
ax.add_patch(czapka)

# Białe wykończenie czapki i pompon
rysuj_prostokat(3.7, 7.2, 2.6, 0.4, bialy)
rysuj_kolo(pompon_x, pompon_y, 0.3, bialy)

# Guziki
for y in [4.3, 4.7, 5.1]:
    rysuj_kolo(5, y, 0.1, czarny)

# Świąteczny napis
ax.text(5, 9.5, 'Wesołych Świąt!', fontsize=24, color=zloty, fontweight='bold', ha='center')

# Ukrycie osi
ax.set_xticks([])
ax.set_yticks([])
for krawedz in ax.spines.values():
    krawedz.set_visible(False)

st.pyplot(fig)
