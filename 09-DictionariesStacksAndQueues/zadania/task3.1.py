# Zadanie 3.1: demonstruje działanie stosu (LIFO) – dodaje liczby na stos, sumuje dwie ostatnie oraz resztę elementów.

import queue  # Importuje moduł 'queue' udostępniający gotowe struktury kolejek i stosów.

numbers = queue.LifoQueue()  # Tworzy stos LIFO (Last In, First Out – ostatni na wejściu, pierwszy na wyjściu).
for n in [2, 3, 7, 4, 1, 9, 8]:  # Przechodzi kolejno przez podane liczby z listy.
    numbers.put(n)  # Odkłada każdą kolejną liczbę na sam wierzch stosu (na samym wierzchu wyląduje 8, pod nią 9).

last_two_sum = numbers.get() + numbers.get()  # Zdejmuje dwie liczby z wierzchu stosu (najpierw 8, potem 9) i dodaje je do siebie (wynik: 17).
print('Sum of last two:', last_two_sum)  # Wyświetla obliczoną sumę dwóch ostatnich liczb.

remaining_sum = 0  # Inicjuje zmienną na sumę pozostałych elementów na stosie.
while not numbers.empty():  # Powtarza pętlę tak długo, jak stos nie jest jeszcze pusty.
    remaining_sum += numbers.get()  # Zdejmuje kolejny element z wierzchu stosu i dodaje go do sumy.
print('Sum of remaining:', remaining_sum)  # Wyświetla sumę wszystkich pozostałych liczb ze stosu (wynik: 17).
