# Zadanie 7.10: odgadnięcie wyniku rzutu kostką wykonanego przez komputer.

import random  # Importujemy moduł random, żeby komputer mógł wylosować swoją liczbę.
computer = random.randint(1, 6)  # Losujemy tajny wynik komputera z zakresu od 1 do 6.
you = int(input('Guess the dice number (1-6): '))  # Wczytujemy typ użytkownika i konwertujemy wpisany tekst na liczbę całkowitą.
you_won = you == computer  # Porównujemy za pomocą operatora ==, czy typ gracza jest równy wylosowanej przez komputer liczbie.
print(f'You won: {you_won}')  # Wyświetlamy wynik logiczny: True, jeśli udało się odgadnąć, lub False w przeciwnym razie.