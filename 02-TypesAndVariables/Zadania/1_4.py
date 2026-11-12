# Zadanie 1.4: symulacja pięciu rzutów kostką.
# Uruchom plik w VS Code, aby zobaczyć pięć losowych wyników.

import random  # Wczytujemy bibliotekę do losowania liczb.

print("Dice rolling simulator")  # Wyświetla tytuł programu na ekranie.
for i in range(5):  # Pętla wykonuje się 5 razy, żeby wykonać 5 rzutów.
    dice_roll = random.randint(1, 6)  # Losuje całkowitą liczbę od 1 do 6 (jak na zwykłej kostce).
    print(dice_roll, end=" ")  # Wyświetla wylosowaną liczbę i daje spację zamiast nowej linii.
print()  # Przechodzi do nowej linii po wypisaniu wszystkich rzutów.