# Zadanie 1.5: odczytuje plik linijka po linijce i wypisuje ponumerowaną listę.

with open('countries.txt', 'r') as file:  # Otwiera plik countries.txt w trybie do odczytu ('r') i automatycznie go zamknie po zakończeniu bloku.
    counter = 1  # Tworzy licznik wierszy i ustawia jego wartość początkową na 1.
    for line in file:  # Przechodzi kolejno przez każdą linijkę tekstu zapisaną w otwartym pliku.
        print(f'{counter}. {line}', end="")  # Wypisuje numer oraz treść linii; end="" zapobiega dodawaniu pustych linii, bo 'line' ma już znak nowej linii.
        counter += 1  # Zwiększa wartość licznika o 1 przed przejściem do kolejnej linijki pliku.
