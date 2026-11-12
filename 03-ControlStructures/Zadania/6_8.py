# Zadanie 6.8: sprawdzenie, czy obie osoby są pełnoletnie.

person1_name = input('Enter first person name: ')  # Pobieramy imię pierwszej osoby jako ciąg znaków (string).
person1_age = int(input('Enter first person age: '))  # Pobieramy wiek pierwszej osoby i konwertujemy go na liczbę całkowitą (int).
person2_name = input('Enter second person name: ')  # Pobieramy imię drugiej osoby.
person2_age = int(input('Enter second person age: '))  # Pobieramy wiek drugiej osoby jako liczbę całkowitą (int).
if person1_age >= 18 and person2_age >= 18:  # Używamy operatora logicznego and, aby sprawdzić, czy zarówno pierwsza, jak i druga osoba mają ukończone co najmniej 18 lat.
    print(f'Both {person1_name} and {person2_name} are adults')  # Informujemy, że obie osoby spełniają warunek pełnoletności.
else:  # Klauzula else obsługuje przypadek, gdy chociaż jedna z osób (lub obie) ma mniej niż 18 lat.
    print(f'Either {person1_name} or {person2_name} is not an adult')  # Informujemy o niespełnieniu kryterium pełnoletności przez co najmniej jedną z osób.