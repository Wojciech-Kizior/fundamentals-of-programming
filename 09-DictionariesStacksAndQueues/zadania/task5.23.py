# Zadanie 5.23: wyświetla w tabeli ostatnie 10 kursów kupna i sprzedaży waluty EUR z pliku JSON.

import json  # Importuje moduł 'json' do obsługi danych z kursami walut.

with open('euro.json', 'r', encoding='utf-8') as file:  # Otwiera plik euro.json do odczytu z kodowaniem UTF-8.
    data = json.load(file)  # Parsuje zawartość pliku JSON jako słownik Pythona.

print(f"{'Date':<15}{'Buying Rate':<15}{'Selling Rate':<15}")  # Wypisuje nagłówki kolumn wyrównane do lewej na szerokość 15 znaków każda.
print('=' * 45)  # Drukuje poziomą linię złożoną z 45 znaków '=' oddzielającą nagłówek od danych.
for rate in data['rates']:  # Przechodzi po kolei przez każdy wpis kursu na liście pod kluczem 'rates'.
    date = rate['effectiveDate']  # Pobiera datę publikacji kursu.
    bid = rate['bid']  # Pobiera kurs kupna waluty (cena, po której bank kupuje EUR).
    ask = rate['ask']  # Pobiera kurs sprzedaży waluty (cena, po której bank sprzedaje EUR).
    print(f"{date:<15}{bid:<15}{ask:<15}")  # Wypisuje datę oraz oba kursy w równo sformatowanych kolumnach.
