# Zadanie 3.3: zniżka dla osób poniżej 18 lat lub od 65 lat.
# Przykłady: 72, 65 i 17 -> zniżka; 64 i 18 -> brak zniżki.

age = int(input('Enter your age: '))  # Wczytujemy wiek użytkownika z klawiatury i konwertujemy wpisany tekst na liczbę całkowitą (int).
if age < 18 or age >= 65:  # Sprawdzamy za pomocą operatora logicznego 'or', czy spełniony jest co najmniej jeden warunek uprawniający do zniżki (wiek poniżej 18 lat lub 65 lat i więcej).
    print('Discount is available')  # Wyświetlamy informację, że zniżka przysługuje w tym przedziale wiekowym.
else:  # Klauzula else obsługuje wszystkie pozostałe przypadki, czyli osoby dorosłe w wieku od 18 do 64 lat włącznie.
    print('Discount is not available')  # Informujemy o braku zniżki dla tego wieku.