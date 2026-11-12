# Zadanie 3.5: długość przekątnej prostokąta o bokach 5 i 8.

import math  # Wczytuje bibliotekę matematyczną, żeby móc użyć funkcji pierwiastka (sqrt).

a = 5  # Zapisuje długość pierwszego boku prostokąta w zmiennej a.
b = 8  # Zapisuje długość drugiego boku prostokąta w zmiennej b.
diagonal = math.sqrt(a ** 2 + b ** 2)  # Liczy przekątną z twierdzenia Pitagorasa (pierwiastek z sumy kwadratów boków).
print("Przekątna prostokąta:", diagonal)  # Wyświetla obliczoną długość przekątnej.