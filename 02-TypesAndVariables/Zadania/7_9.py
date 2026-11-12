# Zadanie 7.9: sprawdzenie, czy na kostce wypadło 1 lub 6.

import random  # Importujemy moduł random, aby móc skorzystać z funkcji losowania.
dice_roll = random.randint(1, 6)  # Losujemy liczbę całkowitą z przedziału od 1 do 6, symulując rzut standardową kostką.
special_number = dice_roll == 1 or dice_roll == 6  # Używamy operatora or, aby sprawdzić, czy wylosowana liczba to 1 lub 6.
print(f'Dice rolled: {dice_roll}')  # Wyświetlamy wylosowaną liczbę oczek.
print(f'Special number (1 or 6): {special_number}')  # Wyświetlamy wynik logiczny (True/False) w zależności od tego, czy warunek został spełniony.