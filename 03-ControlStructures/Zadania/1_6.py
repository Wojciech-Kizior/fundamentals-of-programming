# Zadanie 1.6: liczba parzysta lub nieparzysta.

number = int(input('Enter number: '))  # Wczytujemy liczbę całkowitą podaną przez użytkownika.
if number % 2 == 0:  # Sprawdzamy za pomocą operatora modulo (%), czy reszta z dzielenia liczby przez 2 jest równa 0.
    print(f'{number} is even')  # Wyświetlamy informację, że wczytana liczba jest parzysta.
else:  # Klauzula else obsługuje pozostałe przypadki, w których reszta z dzielenia przez 2 nie wynosi 0.
    print(f'{number} is odd')  # Wyświetlamy informację, że wczytana liczba jest nieparzysta.