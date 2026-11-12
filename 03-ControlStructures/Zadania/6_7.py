# Zadanie 6.7: grupa wiekowa według granic z polecenia.

age = int(input('Enter your age: '))  # Pobieramy od użytkownika wiek w pełnych latach i konwertujemy wpisany tekst na liczbę całkowitą (int).
if age < 0:  # Sprawdzamy, czy podany wiek jest mniejszy od zera (co jest wartością fizycznie niemożliwą i błędną).
    print('Incorrect age')  # Informujemy użytkownika o podaniu niepoprawnej wartości wieku.
elif age < 13:  # Po wykluczeniu liczb ujemnych sprawdzamy, czy wiek jest mniejszy niż 13 lat.
    print('Child')  # Wyświetlamy etykietę grupy wiekowej: dziecko (Child).
elif age <= 19:  # Sprawdzamy kolejny przedział – wiek od 13 do 19 lat włącznie (okres nastoletni).
    print('Teen')  # Wyświetlamy etykietę: nastolatek (Teen).
elif age <= 64:  # Sprawdzamy przedział dla osób dorosłych (od 20 do 64 lat włącznie).
    print('Adult')  # Wyświetlamy etykietę: dorosły (Adult).
else:  # Klauzula else obsługuje wszystkie pozostałe przypadki – czyli wiek wynoszący 65 lat lub więcej.
    print('Senior')  # Wyświetlamy etykietę: senior (Senior).