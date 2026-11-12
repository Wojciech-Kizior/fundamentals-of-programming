# Zadanie 2.6: rozpoznanie liczby dodatniej, ujemnej lub zera.

number = float(input('Enter number: '))  # Pobieramy liczbę od użytkownika i konwertujemy ją na typ zmiennoprzecinkowy (float), dzięki czemu możemy podać również wartości z częścią dziesiętną.
if number > 0:  # Sprawdzamy za pomocą instrukcji if, czy wczytana liczba jest większa od zera.
    print(f'Number {number:g} is positive')  # Wyświetlamy informację, że liczba jest dodatnia; formatowanie :g usuwa zbędne końcowe zera po kropce.
elif number < 0:  # Sprawdzamy za pomocą elif, czy liczba jest mniejsza od zera (gdy pierwszy warunek nie był spełniony).
    print(f'Number {number:g} is negative')  # Wyświetlamy informację, że liczba jest ujemna.
else:  # Klauzula else obsługuje jedyny pozostały przypadek, w którym liczba nie jest ani dodatnia, ani ujemna.
    print('Number is 0')  # Informujemy użytkownika, że wpisaną wartością jest zero.