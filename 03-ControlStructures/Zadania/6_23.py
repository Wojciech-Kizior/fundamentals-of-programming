# Zadanie 6.23: tabliczka mnożenia podanej liczby przez liczby od 1 do 10.

number = int(input('Enter number: '))  # Dane: wpisana liczba

for multiplier in range(1, 11):  # Pętla od 1 do 10
    print(f'{number} x {multiplier} = {number * multiplier}')  # Wynik: iloczyn