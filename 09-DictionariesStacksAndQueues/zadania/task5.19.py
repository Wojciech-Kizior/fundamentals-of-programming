# Zadanie 5.19: analizuje rezerwacje hotelowe z pliku JSON i oblicza statystyki pokoi oraz przychodów.

import json  # Importuje moduł 'json' do wczytania bazy rezerwacji.

def count_rooms(reservations):  # Funkcja zwracająca łączną liczbę rezerwacji (pokoi).
    return len(reservations)  # Zwraca długość listy wszystkich rezerwacji.

def count_paid(reservations):  # Funkcja zliczająca opłacone rezerwacje.
    count = 0  # Zeruje licznik opłaconych rezerwacji.
    for r in reservations:  # Przechodzi przez każdą rezerwację na liście.
        if r['paid']:  # Sprawdza, czy wartość pod kluczem 'paid' wynosi True.
            count += 1  # Zwiększa licznik o 1.
    return count  # Zwraca liczbę opłaconych rezerwacji.

def count_unpaid(reservations):  # Funkcja zliczająca nieopłacone rezerwacje.
    count = 0  # Zeruje licznik nieopłaconych rezerwacji.
    for r in reservations:  # Przechodzi przez każdą rezerwację na liście.
        if not r['paid']:  # Sprawdza, czy wartość pod kluczem 'paid' wynosi False.
            count += 1  # Zwiększa licznik o 1.
    return count  # Zwraca liczbę nieopłaconych rezerwacji.

def total_paid_value(reservations):  # Funkcja obliczająca łączną wartość opłaconych rezerwacji.
    total = 0  # Zeruje sumę przychodów.
    for r in reservations:  # Iteruje przez wszystkie rezerwacje.
        if r['paid']:  # Jeśli rezerwacja została opłacona:
            total += r['nights'] * r['price_per_night']  # Mnoży liczbę nocy przez cenę za noc i dodaje do sumy.
    return total  # Zwraca całkowitą wartość opłaconych pobytów.

def total_unpaid_value(reservations):  # Funkcja obliczająca łączną wartość nieopłaconych rezerwacji.
    total = 0  # Zeruje sumę zaległych płatności.
    for r in reservations:  # Iteruje przez wszystkie rezerwacje.
        if not r['paid']:  # Jeśli rezerwacja nie została jeszcze opłacona:
            total += r['nights'] * r['price_per_night']  # Mnoży liczbę nocy przez cenę za noc i dodaje do sumy.
    return total  # Zwraca całkowitą wartość nieopłaconych pobytów.

with open('reservations.json', 'r', encoding='utf-8') as file:  # Otwiera plik reservations.json do odczytu.
    data = json.load(file)  # Wczytuje całą strukturę JSON jako słownik Pythona.

reservations = data['reservations']  # Wyciąga właściwą listę rezerwacji zapisaną pod głównym kluczem 'reservations'.

print('Number of rooms:', count_rooms(reservations))  # Wyświetla łączną liczbę pokoi/rezerwacji.
print('Number of paid reservations:', count_paid(reservations))  # Wyświetla liczbę opłaconych rezerwacji.
print('Number of unpaid reservations:', count_unpaid(reservations))  # Wyświetla liczbę nieopłaconych rezerwacji.
print('Total value of paid reservations:', round(total_paid_value(reservations), 2))  # Wyświetla sumę wpłat zaokrągloną do 2 miejsc po przecinku.
print('Total value of unpaid reservations:', round(total_unpaid_value(reservations), 2))  # Wyświetla sumę nieopłaconych rezerwacji zaokrągloną do 2 miejsc.
