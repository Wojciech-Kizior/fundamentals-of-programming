# Zadanie 1.7: wynagrodzenie bez premii lub z premią 30%.
# Używamy 30% wymaganych w poleceniu, zamiast przykładowych 15% ze szkieletu kodu.

basic_salary = 5000  # Zapisujemy podstawowe wynagrodzenie pracownika.
total_salary = 0  # Inicjalizujemy zmienną przechowującą całkowite wynagrodzenie wartością początkową 0.
bonus = 0.30  # Definiujemy wysokość premii jako ułamek dziesiętny reprezentujący 30%.
is_bonus = input('Does the employee receive a bonus? (Y/N): ').strip().upper() == 'Y'  # Wczytujemy odpowiedź użytkownika, usuwamy zbędne spacje, zamieniamy na wielkie litery i sprawdzamy, czy wpisano 'Y'.
if is_bonus:  # Sprawdzamy, czy pracownik otrzymuje premię (czy zmienna logiczna ma wartość True).
    total_salary = basic_salary + basic_salary * bonus  # Obliczamy całkowite wynagrodzenie jako sumę podstawy i doliczonej do niej premii.
else:  # Klauzula else wykonuje się, gdy pracownik nie otrzymuje premii (is_bonus to False).
    total_salary = basic_salary  # Pozostawiamy całkowite wynagrodzenie równe stawce podstawowej.
print(f'Basic salary: {basic_salary:.2f}')  # Wyświetlamy wynagrodzenie podstawowe sformatowane do dwóch miejsc po kropce.
print(f'Bonus included? {is_bonus}')  # Wyświetlamy status przyznania premii (True lub False).
print(f'Total salary: {total_salary:.2f}')  # Wyświetlamy ostateczne całkowite wynagrodzenie z dwiema cyframi po kropce.