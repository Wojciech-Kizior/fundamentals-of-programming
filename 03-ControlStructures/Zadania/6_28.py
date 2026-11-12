# Zadanie 6.28: pierwsze dwadzieścia wyrazów ciągu Fibonacciego.

first = 0   # Dane: pierwszy wyraz ciągu (0)
second = 1  # Dane: drugi wyraz ciągu (1)

for index in range(20):  # Pętla wykonująca się dokładnie 20 razy
    print(first, end=' ')  # Wynik: wyświetla bieżący wyraz ciągu
    next_number = first + second  # Oblicza kolejny wyraz
    first = second                # Przesuwa wskaźniki do przodu
    second = next_number          # Aktualizuje drugi wyraz
print()