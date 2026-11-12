# Zadanie 6.10: podstawowe operacje na tytule filmu.
movie = "The Lord of the Rings: The Return of the King"  # Zapisujemy pełny tytuł filmu w zmiennej tekstowej.
print("Number of characters:", len(movie))  # Używamy funkcji len(), żeby policzyć wszystkie znaki w tytule (wliczając spacje i dwukropek).
print("Uppercase:", movie.upper())  # Metoda .upper() zamienia wszystkie litery w tytule na wielkie.
print("Lowercase:", movie.lower())  # Metoda .lower() zamienia wszystkie litery w tytule na małe.
print("Number of e letters:", movie.count("e"))  # Metoda .count() zlicza, ile razy podana litera ('e') pojawia się w tekście.
print("Position of Lord:", movie.find("Lord"))  # Metoda .find() zwraca numer indeksu, od którego zaczyna się szukane słowo ('Lord' zaczyna się od pozycji 4).
print("Position of dragon:", movie.find("dragon"))  # Jeśli szukanego słowa nie ma w tekście, metoda .find() zwraca wartość -1.