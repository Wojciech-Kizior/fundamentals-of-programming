# Zadanie 2.4: prosty kalkulator czterech działań.

number1 = float(input('Enter first number: '))  # Pobieramy pierwszą liczbę od użytkownika i konwertujemy ją na typ zmiennoprzecinkowy (float).
number2 = float(input('Enter second number: '))  # Pobieramy drugą liczbę, również jako float.
operator = input('Enter operator (+, -, *, /): ').strip()  # Wczytujemy symbol operacji matematycznej i usuwamy z niego ewentualne spacje brzegowe.
result = None  # Inicjalizujemy zmienną result wartością None, zakładając brak wyniku przed wykonaniem obliczeń.
if operator == '+':  # Sprawdzamy za pomocą instrukcji if, czy wybrano operację dodawania.
    result = number1 + number2  # Dodajemy obie liczby do siebie i zapisujemy wynik.
elif operator == '-':  # Sprawdzamy za pomocą elif, czy wybrano odejmowanie.
    result = number1 - number2  # Odejmujemy drugą liczbę od pierwszej.
elif operator == '*':  # Sprawdzamy za pomocą kolejnego elif, czy wybrano mnożenie.
    result = number1 * number2  # Mnożymy obie liczby przez siebie.
elif operator == '/':  # Sprawdzamy, czy wybrano operację dzielenia.
    if number2 != 0:  # Umieszczamy zagnieżdżoną instrukcję warunkową, aby upewnić się, że dzielnik nie jest zerem.
        result = number1 / number2  # Dzielimy pierwszą liczbę przez drugą.
    else:  # Klauzula else dla zagnieżdżonego warunku obsługuje próbę dzielenia przez zero.
        print('Cannot divide by zero')  # Wyświetlamy czytelny komunikat o błędzie, zapobiegając awarii programu.
else:  # Klauzula else dla głównego łańcucha if-elif obsługuje nierozpoznane symbole operatorów.
    print('Incorrect operator')  # Informujemy użytkownika o podaniu nieprawidłowego znaku działania.
if result is not None:  # Sprawdzamy, czy udało się poprawnie obliczyć wynik (czy zmienna result nie jest już równa None).
    print(f'{number1:g} {operator} {number2:g} = {result:g}')  # Wyświetlamy pełne równanie z wynikiem; formatowanie :g usuwa zbędne końcowe zera dziesiętne.