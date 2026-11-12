# Zadanie 5.7: odliczanie, którego ostatnie pięć sekund jest zapisane słowami.

import time  # Importujemy wbudowany moduł time, który udostępnia funkcję sleep() pozwalającą wstrzymać działanie programu na określoną liczbę sekund.
countdown = int(input("Enter the number of seconds to count down: "))  # Wczytujemy od użytkownika początkową liczbę sekund i konwertujemy ją na liczbę całkowitą (int).
while countdown > 0:  # Pętla while powtarza instrukcje tak długo, jak długo wartość zmiennej countdown jest większa od zera.
    if countdown == 5:  # Sprawdzamy, czy do końca odliczania zostało dokładnie 5 sekund.
        print("five")  # Wyświetlamy słowo "five" zamiast liczby 5.
    elif countdown == 4:  # Sprawdzamy, czy pozostały 4 sekundy.
        print("four")  # Wyświetlamy słowo "four".
    elif countdown == 3:  # Sprawdzamy, czy zostały 3 sekundy.
        print("three")  # Wyświetlamy słowo "three".
    elif countdown == 2:  # Sprawdzamy, czy zostały 2 sekundy.
        print("two")  # Wyświetlamy słowo "two".
    elif countdown == 1:  # Sprawdzamy, czy została ostatnia sekunda.
        print("one")  # Wyświetlamy słowo "one".
    else:  # Klauzula else obsługuje wszystkie wcześniejsze sekundy, których liczba jest większa niż pięć.
        print(countdown)  # Wyświetlamy standardową wartość liczbową pozostałego czasu.
    countdown -= 1  # Zmniejszamy wartość zmiennej countdown o 1 w każdym obiegu pętli (skrót od: countdown = countdown - 1).
    time.sleep(1)  # Czekamy dokładnie 1 sekundę przed przejściem do kolejnego obiegu pętli, co nadaje odliczaniu realistyczne tempo.
print("Time's up!")  # Wyświetlamy ostateczny komunikat informujący o zakończeniu odliczania po wyjściu z pętli.