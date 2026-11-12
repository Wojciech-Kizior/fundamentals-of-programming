# Zadanie 8.5: odczytanie kodu banku i kraju z kodu SWIFT.
# Przykłady: BPKOPLPW -> BPKO i PL; CHASUS33 -> CHAS i US; DEUTDEFF -> DEUT i DE.

swift = input('Enter SWIFT code: ').strip().upper()  # Wczytujemy kod SWIFT od użytkownika, usuwamy spacje z brzegu i zamieniamy wszystkie litery na wielkie.
bank_code = swift[0:4]  # Pobieramy pierwsze cztery znaki za pomocą wycinka [0:4], które stanowią kod banku.
country_code = swift[4:6]  # Pobieramy kolejne dwa znaki (indeksy 4 i 5), które reprezentują dwuliterowy kod kraju.
print(f'Bank Code: {bank_code}')  # Wyświetlamy odczytany kod banku.
print(f'Country Code: {country_code}')  # Wyświetlamy odczytany kod kraju.