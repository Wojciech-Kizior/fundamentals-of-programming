# Moduł taxi.py: definiuje klasę TaxiRide obliczającą opłatę za przejazd taksówką i drukującą paragon.

class TaxiRide:  # Definiuje klasę TaxiRide modelującą pojedynczy kurs taksówką.
    def __init__(self, rate_per_km):  # Konstruktor przyjmujący stawkę za kilometr (w €).
        self.rate_per_km = rate_per_km  # Zapisuje stawkę za kilometr w atrybucie obiektu.
        self.distance = 0  # Ustawia początkowy dystans kursu na 0 km.
        self.fare = 0  # Ustawia początkową opłatę za przejazd na 0 €.

    def calculate_fare(self, distance):  # Metoda obliczająca koszt przejazdu dla podanego dystansu.
        self.distance = distance  # Zapisuje przejechany dystans w atrybucie obiektu.
        self.fare = self.distance * self.rate_per_km  # Oblicza łączną opłatę (dystans * stawka za km).

    def print_receipt(self):  # Metoda wyświetlająca paragon za wykonany kurs.
        print('TAXI RECEIPT')  # Nagłówek paragonu.
        print(f'Distance: {self.distance} km')  # Wyświetla przejechany dystans.
        print(f'Rate: €{self.rate_per_km}/km')  # Wyświetla stawkę za kilometr.
        print(f'Fare: €{self.fare}')  # Wyświetla całkowitą kwotę do zapłaty.
        print()  # Wypisuje pustą linię oddzielającą kolejne paragony.


def main():  # Główna funkcja demonstrująca działanie klasy TaxiRide.
    ride1 = TaxiRide(2)  # Tworzy pierwszy przejazd ze stawką 2 €/km.
    ride1.calculate_fare(10)  # Oblicza opłatę dla dystansu 10 km (wynik: 20 €).
    ride1.print_receipt()  # Drukuje paragon pierwszego przejazdu.

    ride2 = TaxiRide(3)  # Tworzy drugi przejazd ze stawką 3 €/km.
    ride2.calculate_fare(5)  # Oblicza opłatę dla dystansu 5 km (wynik: 15 €).
    ride2.print_receipt()  # Drukuje paragon drugiego przejazdu.

if __name__ == "__main__":  # Uruchamia funkcję main() przy bezpośrednim wywołaniu pliku.
    main()
