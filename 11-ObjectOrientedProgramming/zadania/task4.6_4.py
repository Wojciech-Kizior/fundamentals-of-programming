# Zadanie 4.6: tworzy konto bankowe, wyświetla saldo oraz wykonuje operacje wpłaty i wypłaty środków.

from bank_account import BankAccount  # Importuje klasę BankAccount z pliku modułu 'bank_account.py'.

account = BankAccount("12 3456 5555 9090 1111 0000 7722")  # Tworzy obiekt konta bankowego o podanym numerze (saldo początkowe 0).
account.show_balance()  # Wyświetla aktualne saldo konta (0.00).
account.deposit(25.30)  # Wpłaca na konto kwotę 25.30.
account.show_balance()  # Wyświetla saldo po wpłacie (25.30).
account.withdraw(31.70)  # Próbuje wypłacić kwotę 31.70 (większą niż saldo – operacja odrzucona z powodu braku środków).
account.show_balance()  # Wyświetla saldo (nadal 25.30).
account.withdraw(14)  # Wypłaca z konta kwotę 14.
account.show_balance()  # Wyświetla końcowe saldo po wypłacie (11.30).
