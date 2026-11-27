# Zadanie 4.8: wyświetla z pliku tylko te nazwy plików, których rozszerzenie ma dokładnie 4 znaki.

with open('files.txt', 'r') as file:  # Otwiera plik files.txt w trybie do odczytu ('r').
    for line in file:  # Czyta plik linijka po linijce.
        line = line.strip()  # Usuwa białe znaki (spacje i znak nowej linii \n) z początku i końca wiersza.
        if line == '':  # Sprawdza, czy linia po oczyszczeniu jest całkowicie pusta.
            continue  # Jeśli jest pusta, pomija ją i przechodzi do kolejnego obrotu pętli.
        extension = line.split('.')[-1]  # Dzieli nazwę pliku po kropce na części i pobiera ostatni element [-1] (czyli samo rozszerzenie).
        if len(extension) == 4:  # Sprawdza, czy długość pobranego rozszerzenia wynosi dokładnie 4 znaki (np. html, jpeg).
            print(line)  # Jeśli tak, wyświetla pełną nazwę tego pliku.
