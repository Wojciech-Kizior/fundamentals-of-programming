# Zadanie 7.8: trzy rzuty kostką i suma uzyskanych oczek.

import random  # Importujemy moduł random, który pozwala generować liczby losowe.
dice_roll_1 = random.randint(1, 6)  # Losujemy wynik pierwszego rzutu standardową kostką (liczba od 1 do 6 włącznie).
dice_roll_2 = random.randint(1, 6)  # Losujemy wynik drugiego rzutu.
dice_roll_3 = random.randint(1, 6)  # Losujemy wynik trzeciego rzutu.
total = dice_roll_1 + dice_roll_2 + dice_roll_3  # Sumujemy liczbę oczek uzyskaną we wszystkich trzech rzutach.
print(f'Dice rolls: {dice_roll_1}, {dice_roll_2}, {dice_roll_3}')  # Wyświetlamy osobno wynik każdego rzutu.
print(f'Sum of dice rolled: {total}')  # Wyświetlamy łączną sumę oczek.