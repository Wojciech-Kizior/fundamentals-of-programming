# Zadanie 6.4: hasło musi mieć przynajmniej 12 znaków.

new_password = input('Enter new password: ')  # Pobieramy od użytkownika nowe hasło jako ciąg znaków (string) za pomocą funkcji input().
if len(new_password) < 12:  # Sprawdzamy za pomocą funkcji len(), czy liczba znaków w haśle jest mniejsza niż wymagane minimum 12.
    print('Password too short (min. 12 chars)')  # Wyświetlamy komunikat ostrzegawczy informujący, że hasło jest za krótkie.
else:  # Klauzula else obsługuje przypadek przeciwny – gdy hasło ma długość co najmniej 12 znaków.
    print('Password length is correct')  # Potwierdzamy, że długość hasła spełnia narzucone wymaganie bezpieczeństwa.