# Zadanie 4.7: suma liczb parzystych od 1 do 10.

total = 0  # Inicjalizujemy zmienną akumulatora wartością 0, w której będziemy sumować wyłącznie liczby parzyste.
for i in range(1, 11):  # Pętla for przechodzi po kolei przez wszystkie liczby całkowite z zakresu od 1 do 10 włącznie (górna granica 11 jest wyłączona).
    if i % 2 != 0:  # Sprawdzamy za pomocą operatora modulo (%), czy reszta z dzielenia liczby przez 2 jest różna od zera (co oznacza liczbę nieparzystą).
        continue  # Instrukcja continue natychmiast przerywa bieżący obieg pętli i przechodzi do kolejnej iteracji, pomijając liczby nieparzyste.
    total += i  # Dodajemy bieżącą liczbę parzystą do dotychczasowej sumy (skrót od: total = total + i).
print(f"Sum of even numbers in the range <1,10> is {total}")  # Wyświetlamy ostateczny wynik sumowania liczb parzystych (2 + 4 + 6 + 8 + 10 = 30).