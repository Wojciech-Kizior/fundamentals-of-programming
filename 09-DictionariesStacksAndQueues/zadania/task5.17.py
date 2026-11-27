# Zadanie 5.17: wczytuje listę miast z pliku JSON i wyświetla szczegółowe informacje o każdym z nich.

import json  # Importuje moduł 'json' do odczytu danych strukturalnych.

with open('cities.json', 'r', encoding='utf-8') as file:  # Otwiera plik cities.json w trybie do odczytu z kodowaniem UTF-8.
    data = json.load(file)  # Wczytuje tablicę obiektów JSON jako listę słowników Pythona.

for city in data:  # Przechodzi po kolei przez każdy słownik (reprezentujący jedno miasto) na liście.
    for key, value in city.items():  # Iteruje przez wszystkie pary klucz-wartość opisujące dane miasto.
        print(key, ':', value)  # Wypisuje nazwę atrybutu miasta oraz jego wartość.
    print()  # Wypisuje pustą linię oddzielającą informacje o kolejnych miastach.
