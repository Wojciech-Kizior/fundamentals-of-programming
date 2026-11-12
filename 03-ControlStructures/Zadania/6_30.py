# Zadanie 6.30: kupon liczb od 1 do 49 w siedmiu wierszach i kolumnach.

for row in range(1, 8):  # Pętla zewnętrzna ustawiająca numer wiersza od 1 do 7
    for number in range(row, 50, 7):  # Pętla wewnętrzna wypisująca liczby z krokiem co 7
        print(number, end=' ')  # Wynik: wyświetla liczbę z odstępem
    print()  # Wynik: przechodzi do nowego wiersza