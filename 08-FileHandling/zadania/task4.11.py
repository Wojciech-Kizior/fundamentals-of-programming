# Zadanie 4.11: oblicza, wyświetla i zapisuje do pliku liczby od 1 do 100 wraz z ich drugą i trzecią potęgą.

with open('powers.txt', 'w') as file:  # Otwiera (lub tworzy) plik powers.txt w trybie do zapisu ('w').
    for i in range(1, 101):  # Generuje kolejne liczby całkowite od 1 do 100 włącznie (101 nie jest uwzględniane).
        line = f"{i},{i**2},{i**3}"  # Tworzy tekst oddzielony przecinkami: liczba, jej kwadrat (i**2) oraz sześcian (i**3).
        print(line)  # Wyświetla przygotowany wiersz na ekranie.
        file.write(line + '\n')  # Zapisuje ten sam wiersz do pliku i dodaje znak nowej linii (\n).
