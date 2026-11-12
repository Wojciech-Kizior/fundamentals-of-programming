# Zadanie 5.5: suma i średnia liczb podawanych do momentu wpisania zera.
# Zero kończy wprowadzanie i nie jest uwzględniane ani w sumie, ani w liczbie danych.

total_sum = 0  # Inicjalizujemy akumulator sumy wartością 0, w którym będziemy gromadzić dodawane liczby.
count = 0  # Inicjalizujemy licznik wprowadzonych liczb wartością 0, co posłuży nam później do wyznaczenia średniej arytmetycznej.
while True:  # Tworzymy pętlę nieskończoną (True), która będzie kontynuować działanie dopóki nie natrafi na instrukcję przerywającą (break).
    number = int(input("Enter a number (0 to stop): "))  # Wczytujemy od użytkownika kolejną liczbę całkowitą i konwertujemy tekst na int.
    if number == 0:  # Sprawdzamy, czy użytkownik wpisał 0, co według polecenia oznacza sygnał zakończenia wprowadzania danych.
        break  # Przerywamy natychmiast działanie pętli while, pomijając dodawanie zera do sumy i zwiększanie licznika.
    total_sum += number  # Dodajemy poprawnie wprowadzoną liczbę do dotychczasowej sumy (skrót od: total_sum = total_sum + number).
    count += 1  # Zwiększamy licznik przetworzonych liczb o 1.
print(f"The total sum of the numbers is: {total_sum}")  # Wyświetlamy ostateczną sumę wszystkich podanych liczb (będzie 0, jeśli od razu wpisano zero).
if count > 0:  # Zabezpieczenie przed błędem dzielenia przez zero: sprawdzamy, czy użytkownik podał chociaż jedną liczbę inną niż zero.
    average = total_sum / count  # Obliczamy średnią arytmetyczną, dzieląc sumę przez całkowitą liczbę wprowadzonych elementów.
    print(f"The arithmetic mean of the numbers is: {average}")  # Wyświetlamy obliczoną średnią arytmetyczną.
else:  # Klauzula else obsługuje przypadek, w którym użytkownik zakończył program od razu, nie podając żadnej liczby (pierwszą wpisaną wartością było 0).
    print("No numbers entered; arithmetic mean cannot be calculated.")  # Informujemy, że średnia nie mogła zostać obliczona z braku danych.