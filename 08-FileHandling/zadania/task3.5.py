# Zadanie 3.5: sprawdza poprawność nazwy użytkownika i hasła za pomocą wyrażeń regularnych.

import re  # Importuje moduł 're' do sprawdzania wzorców tekstowych.

username = input('Enter username: ')  # Pobiera nazwę użytkownika wpisaną z klawiatury.
password = input('Enter password: ')  # Pobiera hasło wpisane z klawiatury.

# Wzorzec dla nazwy użytkownika:
# ^ - początek tekstu, [a-z] - tylko małe litery od a do z, {6,} - minimum 6 znaków, $ - koniec tekstu.
username_pattern = r'^[a-z]{6,}$'

# Wzorzec dla hasła:
# ^ - początek tekstu, [A-Za-z0-9_] - duże i małe litery, cyfry oraz znak podkreślenia, {8,} - minimum 8 znaków, $ - koniec tekstu.
password_pattern = r'^[A-Za-z0-9_]{8,}$'

username_match = re.match(username_pattern, username)  # Sprawdza, czy nazwa użytkownika pasuje do wzorca (zwraca obiekt dopasowania lub None).
password_match = re.match(password_pattern, password)  # Sprawdza, czy hasło pasuje do swojego wzorca.

if username_match and password_match:  # Jeśli oba warunki są spełnione (obie zmienne nie są puste/None):
    print('Username and password are correct')  # Wyświetla komunikat o poprawności danych.
else:  # W przeciwnym razie (gdy chociaż jedno pole nie spełnia wymagań):
    print('Username or password is incorrect')  # Wyświetla komunikat o błędzie.
