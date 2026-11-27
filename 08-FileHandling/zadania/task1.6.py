# Zadanie 1.6: wczytuje zawartość pliku za pomocą funkcji i wyświetla kraje alfabetycznie.

def read_from_file(name):  # Definiuje funkcję przyjmującą nazwę pliku jako argument 'name'.
    with open(name, 'r') as file:  # Otwiera wskazany plik w trybie do odczytu ('r').
        content = file.read()  # Wczytuje całą zawartość pliku jako jeden długi ciąg znaków (tekst).
    return content  # Zwraca wczytany tekst na zewnątrz funkcji.

file_content = read_from_file('countries.txt')  # Wywołuje funkcję dla pliku countries.txt i zapisuje wynik w zmiennej.
file_lines = file_content.splitlines()  # Dzieli cały tekst na listę pojedynczych linii, usuwając znaki nowej linii (\n).

for line in sorted(file_lines):  # Sortuje listę linii alfabetycznie (A-Z) i przechodzi po kolei przez każdy element.
    print(line)  # Wyświetla kolejną posortowaną nazwę kraju na ekranie.
