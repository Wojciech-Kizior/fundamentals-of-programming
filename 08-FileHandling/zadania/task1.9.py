# Zadanie 1.9: wyszukuje i wypisuje ponumerowaną listę pracowników na określonym stanowisku.

job_title = 'Software Engineer'  # Zapisuje nazwę szukanego stanowiska w zmiennej tekstowej.
counter = 1  # Ustawia licznik znalezionych osób na 1.
with open('it_company.csv', 'r') as file:  # Otwiera plik CSV z danymi firmy w trybie do odczytu.
    for line in file:  # Czyta plik wiersz po wierszu.
        if job_title in line:  # Sprawdza, czy w bieżącym wierszu występuje tekst 'Software Engineer'.
            print(counter, line, end="")  # Jeśli tak, wyświetla numer porządkowy oraz dane pracownika.
            counter += 1  # Zwiększa licznik tylko wtedy, gdy znaleziono pasującego pracownika.
