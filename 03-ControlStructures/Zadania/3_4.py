# Zadanie 3.4: przynajmniej jedna liczba nie jest ujemna.

x = int(input('Enter first number: '))  # Wczytujemy pierwszą liczbę całkowitą podaną przez użytkownika.
y = int(input('Enter second number: '))  # Wczytujemy drugą liczbę całkowitą podaną przez użytkownika.
if not x < 0 or not y < 0:  # Sprawdzamy za pomocą operatora negacji 'not' oraz 'or', czy co najmniej jedna liczba nie jest mniejsza od zera (czyli jest nieujemna, tj. większa bądź równa zero).
    print(f'At least one of the numbers {x} and {y} is not negative')  # Wyświetlamy potwierdzenie, że przynajmniej jedna z podanych liczb spełnia warunek nieujemności.
else:  # Klauzula else obsługuje przypadek, w którym żaden warunek nie był prawdziwy.
    print(f'Both numbers {x} and {y} are negative')  # Informujemy, że obie wprowadzone liczby są mniejsze od zera (są ujemne).