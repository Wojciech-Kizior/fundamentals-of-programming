# Zadanie 5.6: zastąpienie pętli for pętlą while przy sumowaniu liczb parzystych.

N = 10  # Definiujemy górną granicę zakresu (maksymalną wartość do sprawdzenia) podaną w zadaniu.
sum_even = 0  # Inicjalizujemy akumulator sum_even wartością 0, w którym będziemy gromadzić sumę liczb parzystych.
number = 1  # Inicjalizujemy zmienną sterującą (licznik) wartością 1, od której rozpoczynamy sprawdzanie kolejnych liczb.
while number <= N:  # Pętla while kontynuuje działanie tak długo, jak długo bieżąca wartość zmiennej number jest mniejsza bądź równa górnej granicy N.
    if number % 2 == 0:  # Sprawdzamy za pomocą operatora modulo (%), czy aktualna liczba jest parzysta (czyli czy reszta z dzielenia przez 2 wynosi 0).
        sum_even += number  # Dodajemy znalezioną liczbę parzystą do dotychczasowej sumy (zapis jest skrótem od: sum_even = sum_even + number).
    number += 1  # Zwiększamy zmienną sterującą o 1 w każdym obiegu pętli, co zapewnia postęp i ostateczne zakończenie pętli (zapobiega pętli nieskończonej).
print(f"The sum of even numbers from 1 to {N} is: {sum_even}")  # Wyświetlamy ostateczny wynik sumowania liczb parzystych z zadanego zakresu (dla N = 10 wynik wynosi 30).