# Zadanie 3.2: sprawdzenie przykładowego loginu i hasła z ćwiczenia.

login = 'joe'  # Zapisujemy poprawny przykładowy login wymagany w ćwiczeniu.
password = 'abcd'  # Zapisujemy poprawne hasło przypisane do tego konta.
entered_login = input('Login: ')  # Pobieramy od użytkownika login wpisany z klawiatury.
entered_password = input('Password: ')  # Pobieramy hasło wpisane przez użytkownika.
if login == entered_login and password == entered_password:  # Sprawdzamy za pomocą operatora logicznego 'and', czy zarówno login, jak i hasło są identyczne z wzorcem.
    print('You are logged in')  # Wyświetlamy potwierdzenie udanego logowania tylko wtedy, gdy oba warunki są jednocześnie prawdziwe.
else:  # Klauzula else obsługuje wszystkie pozostałe sytuacje, gdy co najmniej jedna wpisana wartość jest błędna.
    print('Incorrect login or password!!')  # Informujemy użytkownika o podaniu nieprawidłowego loginu lub hasła.