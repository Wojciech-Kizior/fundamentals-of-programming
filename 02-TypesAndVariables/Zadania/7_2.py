# Zadanie 7.2: hasło musi zawierać co najmniej 8 znaków.
# Przykłady: university i peter123 -> True; seven i anna333 -> False.

password = input('Enter password: ')  # Wczytujemy hasło podane przez użytkownika jako tekst.
password_ok = len(password) >= 8  # Używamy funkcji len(), żeby sprawdzić, czy długość hasła wynosi co najmniej 8 znaków.
print(f'Password length is valid: {password_ok}')  # Wyświetlamy wynik logiczny (True/False) w zależności od tego, czy warunek został spełniony.