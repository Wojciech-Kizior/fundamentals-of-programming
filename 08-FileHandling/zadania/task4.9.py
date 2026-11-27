# Zadanie 4.9: wyszukuje grafików (Graphic Designer) w pliku CSV i wypisuje ich imię, nazwisko oraz e-mail.

import csv  # Importuje wbudowany moduł 'csv' ułatwiający pracę z plikami tabelarycznymi CSV.

print('GRAPHIC DESIGNERS')  # Wyświetla nagłówek raportu.
print('=================')  # Wyświetla linię oddzielającą pod nagłówkiem.

with open('it_company.csv', 'r') as file:  # Otwiera plik it_company.csv w trybie do odczytu ('r').
    reader = csv.DictReader(file)  # Tworzy czytnik, który zamienia każdy wiersz w słownik (kluczami są nazwy kolumn z pierwszego wiersza).
    for row in reader:  # Przechodzi po kolei przez każdy wiersz (słownik) w pliku.
        if row['Job Title'] == 'Graphic Designer':  # Sprawdza, czy wartość w kolumnie 'Job Title' to dokładnie 'Graphic Designer'.
            print(f"{row['First Name']} {row['Last Name']},{row['Email']}")  # Wypisuje sformatowane dane: Imię Nazwisko,Email.
