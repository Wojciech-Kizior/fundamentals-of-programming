# Zadanie 1.8: wyświetla tekst z pliku oraz zlicza wszystkie słowa.

with open('pets.txt', 'r') as file:  # Otwiera plik pets.txt w trybie do odczytu ('r').
    total_words = 0  # Tworzy licznik wszystkich słów i zeruje go na początku.
    for line in file:  # Pobiera z pliku kolejną linijkę tekstu.
        print(line, end="")  # Wypisuje aktualną linijkę na ekranie bez dodawania podwójnego entera.
        words_in_line = len(line.split())  # Dzieli linię po białych znakach (spacjach) na listę słów i liczy ich liczbę funkcją len().
        total_words += words_in_line  # Dodaje liczbę słów z bieżącej linii do ogólnego licznika.

print()  # Wypisuje pustą linię, aby oddzielić tekst pliku od podsumowania.
print('Total number of words:', total_words)  # Wyświetla całkowitą liczbę policzonych słów.
