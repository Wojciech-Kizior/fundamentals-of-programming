# Zadanie 6.21: wypłata kwoty najmniejszą liczbą monet 5, 2 i 1 PLN.

amount = int(input('Enter the amount in PLN: '))  # Dane: wpisana kwota

if amount < 0:
    print('The amount cannot be negative.')  # Wynik: błąd (kwota ujemna)
else:
    coins_5 = amount // 5                    # Oblicza monety 5 PLN
    remaining = amount % 5                   # Reszta po monetach 5 PLN
    coins_2 = remaining // 2                 # Oblicza monety 2 PLN
    coins_1 = remaining % 2                  # Reszta (monety 1 PLN)
    
    print(f'The amount of PLN {amount} in coins:')
    print(f'5 PLN coins: {coins_5}')         # Wynik: liczba monet 5 PLN
    print(f'2 PLN coins: {coins_2}')         # Wynik: liczba monet 2 PLN
    print(f'1 PLN coins: {coins_1}')         # Wynik: liczba monet 1 PLN