# Zadanie 4.10: tworzy obiekt klasy C reprezentującej zbiór punktów na płaszczyźnie i sprawdza warunek dla ćwiartki układu współrzędnych.

from points_c import C  # Importuje klasę C z zewnętrznego pliku modułu 'points_c.py'.

obj = C([[2,3],[1,8],[-6,4],[3,-7]])  # Tworzy obiekt 'obj' przekazując listę współrzędnych czterech punktów [x, y].
print(obj.m(2))  # Wywołuje metodę m(2) sprawdzającą, czy co najmniej 2 punkty leżą w I ćwiartce układu współrzędnych (wynik: True).
print(obj.m(3))  # Wywołuje metodę m(3) sprawdzającą, czy co najmniej 3 punkty leżą w I ćwiartce (wynik: False, bo są tylko dwa: [2,3] i [1,8]).
