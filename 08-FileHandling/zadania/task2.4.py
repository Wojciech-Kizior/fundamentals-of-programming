# Zadanie 2.4: zapisuje pracowników na wybranym stanowisku do osobnego pliku tekstowego.

employees_file = 'it_company.csv'  # Nazwa pliku wejściowego ze wszystkimi pracownikami.
position_file = 'software_engineer.txt'  # Nazwa pliku wyjściowego na przefiltrowane wyniki.
job_title = 'Software Engineer'  # Szukane stanowisko, według którego filtrujemy wiersze.

with open(employees_file, 'r') as in_file:  # Otwiera plik źródłowy do odczytu jako 'in_file'.
    with open(position_file, 'w') as out_file:  # Jednocześnie otwiera plik docelowy do zapisu jako 'out_file'.
        for line in in_file:  # Przechodzi po kolei przez każdą linię z pliku wejściowego.
            if job_title in line:  # Sprawdza, czy dana linia zawiera nazwę szukanego stanowiska.
                out_file.write(line)  # Jeśli warunek jest spełniony, zapisuje całą linię do pliku wyjściowego.
