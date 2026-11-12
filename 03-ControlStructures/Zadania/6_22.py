# Zadanie 6.22: liczby od 1 do 30 i komunikaty o podzielności.

for number in range(1, 31):  # Dane: liczby od 1 do 30
    if number % 3 == 0 and number % 5 == 0:
        print('BINGO', end=' ')  # Wynik: podzielna przez 3 i 5 (15)
    elif number % 3 == 0:
        print('THREE', end=' ')  # Wynik: podzielna przez 3
    elif number % 5 == 0:
        print('FIVE', end=' ')   # Wynik: podzielna przez 5
    else:
        print(number, end=' ')   # Wynik: zwykła liczba
print()