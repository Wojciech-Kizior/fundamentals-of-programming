# Zadanie 3.6: odległość do horyzontu ze wzoru d = 3.57 * pierwiastek z h.
# Wpisz swój wzrost w metrach, aby obliczyć przypadek stania na plaży.
# Przykład do sprawdzenia: dla wzrostu 1.75 m otrzymasz około 4.72 km.

import math  # Bierzemy narzędzia do liczenia pierwiastka.

height = float(input("Podaj wysokość obserwatora w metrach: "))  # Pytamy ile metrów ma człowiek i zmieniamy tekst na liczbę.
distance = 3.57 * math.sqrt(height)  # Liczymy odległość ze wzoru z zadania.
print(f"Odległość do horyzontu: {distance:.2f} km")  # Pokazujemy wynik do 2 miejsc po przecinku.

hotel_height = 20  # Ustalamy wysokość hotelu na 20 metrów.
hotel_distance = 3.57 * math.sqrt(hotel_height)  # Liczymy odległość dla hotelu.
print(f"Z okna na wysokości 20 m: {hotel_distance:.2f} km")  # Pokazujemy wynik dla hotelu.