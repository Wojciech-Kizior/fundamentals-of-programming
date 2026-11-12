# Zadanie 7.1: sprawdzenie warunku wieku podanego w ćwiczeniu.
# To uproszczony warunek z zadania, a nie sprawdzenie rzeczywistych przepisów podatkowych.
# Przykłady: 38 -> False, 27 -> False, 26 -> True, 22 -> True, 18 -> True.

age = int(input('Enter age: '))  # Wczytujemy wiek z klawiatury i zamieniamy wpisany tekst na liczbę całkowitą.
no_tax = age <= 26  # Sprawdzamy za pomocą operatora porównania (<=), czy wiek mieści się w limicie do 26 lat włącznie.
print(f'Exemption from paying taxes: {no_tax}')  # Wyświetlamy wynik logiczny: True, jeśli warunek jest spełniony, lub False w przeciwnym razie.