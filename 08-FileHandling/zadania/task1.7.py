# Zadanie 1.7: oblicza łączną liczbę zaparkowanych samochodów na podstawie danych z pliku.

def read_from_file(name):  # Definiuje funkcję pomocniczą do odczytu całego pliku.
    with open(name) as file:  # Otwiera plik (domyślnie w trybie do odczytu 'r').
        content = file.read()  # Odczytuje całą zawartość pliku jako tekst.
    return content  # Zwraca odczytaną zawartość.

file_content = read_from_file('car_park.txt')  # Wczytuje zawartość pliku car_park.txt do zmiennej.
file_lines = file_content.splitlines()  # Rozbija tekst na listę osobnych linii (każda linia to liczba zapisana jako tekst).

total = 0  # Tworzy zmienną przechowującą sumę aut i ustawia ją na 0.
for line in file_lines:  # Przechodzi po kolei przez każdy wiersz z listy.
    total += int(line)  # Zamienia tekst z danej linii na liczbę całkowitą (int) i dodaje ją do sumy 'total'.

print('Total cars parked:', total)  # Wyświetla tekst oraz obliczoną łączną liczbę samochodów.
