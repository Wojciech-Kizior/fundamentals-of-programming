# Zadanie 4.12: rozdziela książki z pliku CSV do osobnych plików tekstowych na podstawie ich gatunku.

import csv  # Importuje moduł 'csv' do odczytu bazy książek.

def genre_filename(genre):  # Definiuje funkcję zwracającą nazwę pliku docelowego dla podanego gatunku książki.
    if genre == 'Fantasy':  # Jeśli gatunek to Fantasy:
        return 'books_fantasy.txt'  # Zwraca nazwę pliku dla fantastyki.
    elif genre == 'Historical':  # W przeciwnym razie, jeśli gatunek to Historical:
        return 'books_historical.txt'  # Zwraca nazwę pliku dla książek historycznych.
    elif genre == 'Romance':  # W przeciwnym razie, jeśli gatunek to Romance:
        return 'books_romance.txt'  # Zwraca nazwę pliku dla romansów.
    elif genre == 'Classic':  # W przeciwnym razie, jeśli gatunek to Classic:
        return 'books_classic.txt'  # Zwraca nazwę pliku dla klasyki.
    else:  # Dla wszystkich pozostałych gatunków (np. Fiction):
        return None  # Zwraca None (brak pliku — książka zostanie pominięta).

def save_book(book):  # Definiuje funkcję zapisującą dane pojedynczej książki do odpowiedniego pliku.
    target_file = genre_filename(book['Genre'])  # Ustala nazwę pliku docelowego na podstawie gatunku książki.
    if target_file:  # Sprawdza, czy funkcja zwróciła nazwę pliku (czyli czy wartość nie jest None).
        with open(target_file, 'a') as file:  # Otwiera plik docelowy w trybie dopisywania ('a'), aby nie nadpisać wcześniejszych książek.
            file.write(f"{book['Title']},{book['Author']},{book['Year']}\n")  # Zapisuje tytuł, autora i rok wydania oddzielone przecinkami.

with open('books.csv', 'r') as file:  # Otwiera główny plik books.csv w trybie do odczytu ('r').
    reader = csv.DictReader(file)  # Wczytuje dane jako słowniki z kluczami odpowiadającymi nagłówkom kolumn.
    for book in reader:  # Przechodzi po kolei przez każdą książkę w pliku CSV.
        save_book(book)  # Wywołuje funkcję zapisującą daną książkę do właściwego pliku gatunkowego.

print('Done!')  # Wyświetla komunikat informujący o zakończeniu przetwarzania wszystkich książek.
