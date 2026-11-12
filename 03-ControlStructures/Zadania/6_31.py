# Zadanie 6.31: dwadzieścia losowych liczb całkowitych z przedziału od 5 do 10.

import random  # Dołącza moduł random umożliwiający losowanie liczb

for index in range(20):  # Pętla wykonująca się dokładnie 20 razy
    number = random.randint(5, 10)  # Dane/Wynik: losuje liczbę całkowitą z przedziału od 5 do 10 włącznie
    print(number, end=' ')  # Wynik: wyświetla wylosowaną liczbę ze spacją
print()