# Zadanie 4.11: tworzy obiekt stadionu z liczbą kibiców w sektorach, aktualizuje jeden z sektorów i sumuje kibiców w wybranych sektorach.

from stadium_c import C  # Importuje klasę C (reprezentującą stadion) z pliku modułu 'stadium_c.py'.

stadium = C({"A":120, "D":150, "G":90, "K":110})  # Tworzy obiekt stadionu ze słownikiem sektorów i początkową liczbą kibiców.
stadium.m1("G", 130)  # Wywołuje metodę m1, aby zmienić liczbę kibiców w sektorze "G" z 90 na 130.
print(stadium.m2("GD"))  # Oblicza i wyświetla sumę kibiców w sektorach "G" oraz "D" (130 + 150 = 280).
print(stadium.m2("KEJ"))  # Oblicza i wyświetla sumę kibiców w sektorach "K", "E", "J" (istnieje tylko "K" = 110, wynik: 110).
