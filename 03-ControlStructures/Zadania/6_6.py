# Zadanie 6.6: opłata parkingowa zależna od liczby pełnych godzin.
# Dla 0 godzin przyjmujemy brak opłaty; ujemna liczba godzin jest niepoprawna.

hours = int(input('Enter number of parking hours: '))  # Pobieramy od użytkownika liczbę pełnych godzin parkowania i konwertujemy ją na liczbę całkowitą (int).
fee = None  # Inicjalizujemy zmienną fee wartością specjalną None (brak wartości), dopóki nie zweryfikujemy poprawności wprowadzonych danych.
if hours < 0:  # Sprawdzamy za pomocą instrukcji warunkowej, czy użytkownik podał ujemną (błędną) liczbę godzin.
    print('Incorrect number of hours')  # Informujemy o niepoprawnej wartości, jeśli godziny są mniejsze od zera.
elif hours == 0:  # Sprawdzamy specjalny przypadek – zero godzin parkowania.
    fee = 0  # Ustawiamy opłatę na 0, ponieważ pojazd nie parkował.
elif hours <= 2:  # Po odrzuceniu wartości ujemnych i zera sprawdzamy przedział 1–2 godzin.
    fee = 5  # Ustawiamy stałą opłatę w wysokości 5 PLN za pierwszą lub drugą godzinę.
elif hours <= 6:  # Sprawdzamy kolejny przedział – od 3 do 6 godzin włącznie.
    fee = 15  # Ustawiamy opłatę na 15 PLN.
else:  # Klauzula else obsługuje wszystkie pozostałe przypadki – czyli wartości ściśle większe niż 6 godzin.
    fee = 20  # Ustawiamy maksymalną opłatę wynoszącą 20 PLN.
if fee is not None:  # Warunek bezpieczeństwa: wyświetlamy wynik tylko wtedy, gdy opłata została poprawnie obliczona (dane wejściowe były poprawne).
    print(f'Parking fee: {fee} PLN')  # Wyświetlamy ostateczną kwotę do zapłaty w PLN.