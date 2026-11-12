# Zadanie 7.4: obliczenie średnicy drzewa z obwodu.
# Stosujemy wyłącznie uproszczony warunek średnicy co najmniej 50 cm z treści ćwiczenia.
# Przykłady obwodów w cm: 160 -> True, 90 -> False, 230 -> True, 120 -> False.

import math  # Importujemy moduł math, żeby skorzystać z dokładnej stałej math.pi.
circumference = float(input('Enter tree circumference in cm: '))  # Wczytujemy obwód drzewa i zamieniamy tekst na liczbę zmiennoprzecinkową.
diameter = circumference / math.pi  # Obliczamy średnicę drzewa ze wzoru: średnica = obwód / pi.
can_cut_down = diameter >= 50  # Sprawdzamy za pomocą operatora >=, czy średnica wynosi co najmniej 50 cm.
print(f'Tree can be cut down: {can_cut_down}')  # Wyświetlamy wynik logiczny (True/False) określający możliwość wycięcia drzewa.