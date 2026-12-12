# Zadanie 1.2: definiuje klasę Square z metodami obliczającymi pole powierzchni oraz obwód kwadratu.

class Square:  # Definiuje klasę Square reprezentującą figurę geometryczną – kwadrat.
    def __init__(self, a):  # Konstruktor przyjmujący długość boku 'a' podczas tworzenia kwadratu.
        self.a = a  # Zapisuje przekazaną długość boku w atrybucie obiektu self.a.
    def area(self):  # Definiuje metodę obliczającą pole kwadratu.
        return self.a * self.a  # Zwraca wynik mnożenia boku przez bok (a^2).
    def perimeter(self):  # Definiuje nową metodę obliczającą obwód kwadratu.
        return self.a * 4  # Zwraca wynik mnożenia długości boku przez 4.

square1 = Square(4)  # Tworzy obiekt pierwszego kwadratu o boku 4.
square2 = Square(6)  # Tworzy obiekt drugiego kwadratu o boku 6.

print('Square with side 4:')  # Wyświetla nagłówek dla pierwszego kwadratu.
print(f'Area is {square1.area()}, Perimeter is {square1.perimeter()}.')  # Wywołuje metody area() i perimeter() dla square1 i drukuje wynik.
print('Square with side 6:')  # Wyświetla nagłówek dla drugiego kwadratu.
print(f'Area is {square2.area()}, Perimeter is {square2.perimeter()}.')  # Wywołuje metody area() i perimeter() dla square2 i drukuje wynik.
