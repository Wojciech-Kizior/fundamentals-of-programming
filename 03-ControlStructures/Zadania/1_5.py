# Zadanie 1.5: zaliczenie testu po uzyskaniu co najmniej 50% poprawnych odpowiedzi.
# Dla 20 zadań wyniki 20, 11 i 10 oznaczają zaliczenie, a 9 i 0 brak zaliczenia.

total_tasks = 20  # Zapisujemy całkowitą liczbę zadań w teście.
tasks_ok = int(input('Enter number of correct tasks: '))  # Wczytujemy liczbę poprawnie rozwiązanych zadań i konwertujemy wpisany tekst na liczbę całkowitą.
test_passed = False  # Inicjalizujemy zmienną logiczną wartością False, zakładając wstępnie brak zaliczenia.
if tasks_ok >= total_tasks * 0.5:  # Sprawdzamy za pomocą operatora >=, czy wynik wynosi co najmniej 50% wszystkich zadań.
    test_passed = True  # Zmieniamy wartość zmiennej na True, jeśli próg zaliczenia został osiągnięty.
if test_passed:  # Sprawdzamy stan zmiennej logicznej test_passed (czy jej wartość to True).
    print('Congratulations! You passed the test.')  # Wyświetlamy gratulacje i potwierdzenie zaliczenia testu.
else:  # Klauzula else obsługuje sytuację, w której test_passed ma wartość False.
    print('Unfortunately, you failed the test.')  # Wyświetlamy informację o niezaliczeniu testu.