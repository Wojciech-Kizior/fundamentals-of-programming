# Zadanie 5.8: edukacyjny symulator bankomatu z opcją sprawdzenia i zmiany PIN-u.
# To samodzielne rozwiązanie programu atm.py; PIN pozostaje tekstem, aby zachować początkowe zera.

balance = 1000  # Inicjalizujemy początkowe saldo przykładowego konta bankowego kwotą 1000.
pin = "1111"  # Zapisujemy początkowy czterocyfrowy PIN jako ciąg znaków (string), co zabezpiecza przed utratą wiodących zer.
while True:  # Tworzymy pętlę nieskończoną, która cyklicznie wyświetla menu i obsługuje operacje bankomatu aż do momentu wyboru opcji wyjścia.
    print()  # Wstawiamy pustą linię w konsoli, aby oddzielić poszczególne iteracje menu i zapewnić czytelność interfejsu.
    print("ATM Menu:")  # Wyświetlamy nagłówek głównego menu bankomatu.
    print("1. Check balance")  # Opcja 1: wyświetlenie stanu konta.
    print("2. Deposit")  # Opcja 2: wpłata środków na konto.
    print("3. Withdraw")  # Opcja 3: wypłata środków z konta.
    print("4. Exit")  # Opcja 4: zamknięcie programu.
    print("5. Check PIN")  # Opcja 5: weryfikacja poprawności zapisanego PIN-u.
    print("6. Change PIN")  # Opcja 6: procedura bezpiecznej zmiany aktywnego PIN-u.
    choice = input("Choose an option (1-6): ")  # Wczytujemy wybór użytkownika z klawiatury jako tekst.
    if choice == "1":  # Obsługa opcji 1: sprawdzenie salda.
        print(f"Your current balance is: €{balance:.2f}")  # Wyświetlamy aktualne saldo sformatowane do dwóch miejsc po przecinku.
    elif choice == "2":  # Obsługa opcji 2: wpłata gotówki.
        amount = float(input("Enter the amount to deposit: "))  # Wczytujemy kwotę wpłaty i konwertujemy ją na liczbę zmiennoprzecinkową (float).
        if amount > 0:  # Warunek sprawdzający, czy podana kwota jest dodatnia.
            balance += amount  # Dodajemy wpłaconą kwotę do bieżącego salda konta.
            print(f"€{amount:.2f} has been deposited. New balance: €{balance:.2f}")  # Potwierdzamy wpłatę i pokazujemy zaktualizowane saldo.
        else:  # Klauzula else dla kwot ujemnych lub równego zero.
            print("Amount must be positive.")  # Informujemy użytkownika, że kwota wpłaty musi być większa od zera.
    elif choice == "3":  # Obsługa opcji 3: wypłata gotówki.
        amount = float(input("Enter the amount to withdraw: "))  # Wczytujemy żądaną kwotę wypłaty jako float.
        if amount <= 0:  # Sprawdzamy, czy kwota nie jest <= 0.
            print("Amount must be positive.")  # Informujemy, że kwota wypłaty musi być dodatnia.
        elif amount <= balance:  # Sprawdzamy, czy na koncie znajduje się wystarczająca ilość środków.
            balance -= amount  # Odejmujemy wypłacaną kwotę od salda.
            print(f"€{amount:.2f} has been withdrawn. New balance: €{balance:.2f}")  # Potwierdzamy wypłatę i wyświetlamy pozostałe środki.
        else:  # Klauzula else dla sytuacji, gdy żądana kwota przewyższa stan konta.
            print("Insufficient balance.")  # Komunikat o braku wystarczających środków na rachunku.
    elif choice == "4":  # Obsługa opcji 4: wyjście z programu.
        print("Exiting... Thank you for using the ATM!")  # Wyświetlamy pożegnalny komunikat.
        break  # Przerywamy działanie pętli while, kończąc tym samym działanie programu.
    elif choice == "5":  # Obsługa opcji 5: sprawdzenie PIN-u.
        entered_pin = input("Enter your PIN: ")  # Pobieramy wpisany PIN jako tekst, aby zachować ewentualne początkowe zera.
        if entered_pin == pin:  # Porównujemy wprowadzony ciąg z aktualnie zapisaną wartością zmiennej pin.
            print("PIN is correct.")  # Komunikat o poprawności wpisanego PIN-u.
        else:  # Klauzula else dla błędnego PIN-u.
            print("Incorrect PIN.")  # Informujemy o podaniu nieprawidłowego kodu.
    elif choice == "6":  # Obsługa opcji 6: zmiana PIN-u.
        entered_pin = input("Enter your current PIN: ")  # Najpierw pytamy o obecny PIN wcelu autoryzacji operacji.
        if entered_pin == pin:  # Jeśli podany stary PIN zgadza się z aktualnym:
            new_pin = input("Enter a new 4-digit PIN: ")  # Pobieramy propozycję nowego PIN-u jako tekst.
            if len(new_pin) == 4 and new_pin.isdigit():  # Weryfikujemy, czy nowy PIN składa się dokładnie z 4 znaków i czy wszystkie są cyframi.
                pin = new_pin  # Aktualizujemy wartość głównej zmiennej pin na nowo podany kod.
                print("PIN changed successfully.")  # Potwierdzamy pomyślną zmianę kodu PIN.
            else:  # Klauzula else dla nieprawidłowego formatu nowego PIN-u.
                print("PIN must contain exactly 4 digits.")  # Wyjaśniamy wymagania dotyczące struktury kodu (4 cyfry).
        else:  # Klauzula else w przypadku podania błędnego obecnego PIN-u podczas próby zmiany.
            print("Incorrect PIN. PIN was not changed.")  # Informujemy, że kod nie został zmieniony z powodu autoryzacji negatywnej.
    else:  # Klauzula else obsługująca wybór opcji spoza dostępnego zakresu menu (np. inne znaki lub liczby poza 1-6).
        print("Invalid option. Please try again.")  # Proszymy użytkownika o ponowny wybór poprawnej opcji z menu.