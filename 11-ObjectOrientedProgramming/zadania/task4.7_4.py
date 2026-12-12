# Zadanie 4.7: dodaje zestaw liczb do obiektu klasy Statistics i wyświetla liczby oraz statystyki (min, max, średnia, mediana).

from statistics_class import Statistics  # Importuje klasę Statistics z pliku modułu 'statistics_class.py'.

stats = Statistics()  # Tworzy pusty obiekt do gromadzenia liczb i obliczania statystyk.
for n in [12, 37, 6, 9, 17]:  # Przechodzi kolejno przez podane liczby z listy.
    stats.add_number(n)  # Dodaje każdą liczbę do wewnętrznej listy obiektu 'stats'.

stats.show_numbers()  # Wyświetla wszystkie zgromadzone liczby oddzielone spacjami.
stats.show_statistics()  # Oblicza i wyświetla statystyki: minimum, maksimum, średnią arytmetyczną oraz medianę.
