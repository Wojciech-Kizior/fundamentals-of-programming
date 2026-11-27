# Zadanie 4.10: wyświetla produkty z pliku CSV, których cena jest niższa niż 60, a stan magazynowy mniejszy niż 40.

import csv  # Importuje moduł 'csv' do odczytu danych z tabeli.

with open('clothing.csv', 'r') as file:  # Otwiera plik clothing.csv w trybie do odczytu ('r').
    reader = csv.DictReader(file)  # Zamienia każdy wiersz tabeli w słownik z kluczami odpowiadającymi nagłówkom kolumn.
    for row in reader:  # Iteruje przez każdy kolejny produkt (wiersz) z pliku.
        price = float(row['Price'])  # Pobiera cenę jako tekst i zamienia ją na liczbę zmiennoprzecinkową (float), aby móc ją porównać.
        stock = int(row['Stock_Quantity'])  # Pobiera ilość w magazynie jako tekst i zamienia ją na liczbę całkowitą (int).
        if price < 60 and stock < 40:  # Sprawdza oba warunki jednocześnie: cena < 60 ORAZ stan magazynowy < 40.
            print(row['Product_Name'], price, stock)  # Wyświetla nazwę produktu, jego cenę oraz ilość na stanie.
