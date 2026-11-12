# Zadanie 1.4: sprawdzenie, czy saldo wystarcza na zakupy.
# Przykłady: 140, 499 i 500 pozwalają zapłacić; dla 501 i 720 brakuje środków.

account_balance = 500  # Zapisujemy dostępne środki na koncie zgodnie z treścią zadania.
total_payment = float(input('Enter total payment: '))  # Pobieramy kwotę zakupów od użytkownika jako liczbę zmiennoprzecinkową.
if total_payment <= account_balance:  # Sprawdzamy za pomocą operatora <=, czy kwota zakupów mieści się w dostępnym saldzie.
    print('Payment completed')  # Wyświetlamy potwierdzenie udanej płatności, jeśli środki były wystarczające.
else:  # Klauzula 'else' obsługuje sytuację, w której kwota zakupów przewyższa stan konta.
    print('No funds')  # Informujemy o braku środków na koncie.