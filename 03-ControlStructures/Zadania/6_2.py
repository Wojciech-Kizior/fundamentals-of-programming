# Zadanie 6.2: liczenie samogłosek za pomocą while zamiast for.

text = "This is a sample text."  # Zapisujemy przykładowy ciąg znaków w zmiennej tekstowej.
vowels = "aeiouAEIOU"  # Definiujemy zbiór samogłosek (zarówno małych, jak i wielkich), które będziemy wyszukiwać w tekście.
vowel_count = 0  # Inicjalizujemy licznik samogłosek wartością 0, w którym będziemy sumować trafienia.
index = 0  # Inicjalizujemy zmienną indeksu wartością 0, ponieważ indeksowanie znaków w Pythonie rozpoczyna się od zera.
while index < len(text):  # Pętla while działa tak długo, jak długo wartość zmiennej index jest mniejsza niż długość całego tekstu (funkcja len()).
    char = text[index]  # Odczytujemy pojedynczy znak znajdujący się pod aktualnym indeksem w tekście.
    if char in vowels:  # Sprawdzamy za pomocą operatora in, czy odczytany znak znajduje się w naszym zbiórze samogłosek.
        vowel_count += 1  # Zwiększamy licznik samogłosek o 1, jeśli warunek został spełniony (skrót od: vowel_count = vowel_count + 1).
    index += 1  # Zwiększamy indeks o 1 w każdym obiegu, co pozwala przejść do kolejnego znaku i gwarantuje, że pętla w końcu się zakończy.
print(f"The number of vowels in the text is: {vowel_count}")  # Wyświetlamy ostateczną liczbę znalezionych samogłosek (dla przykładowego tekstu wynik wynosi 6).