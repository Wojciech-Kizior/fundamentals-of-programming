# Zadanie 6.3: skrót nazwy uczelni.
university = "Krakow University of Economics"  # Zapisujemy pełną nazwę uczelni jako tekst.
abbreviation = university[0] + university[7] + university[21]  # Wybieramy konkretne litery (K, U, E) za pomocą ich numerów indeksów (licząc od 0).
print(abbreviation)  # Wyświetlamy otrzymany skrót KUE.