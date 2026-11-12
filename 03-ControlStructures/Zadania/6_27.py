# Zadanie 6.27: układ klawiatury liczbowej zapisany dwiema pętlami while.

i = 6  # Dane: wartość startowa (dla wiersza 7, 8, 9)

while i >= 0:  # Zewnętrzna pętla dla wierszy
    j = 1
    while j <= 3:  # Wewnętrzna pętla dla 3 kolumn
        print(f'{i + j}', end=' ')  # Wynik: wyświetla cyfrę z odstępem
        j += 1
    print()  # Przejście do nowej linii
    i -= 3   # Przejście do niższego wiersza