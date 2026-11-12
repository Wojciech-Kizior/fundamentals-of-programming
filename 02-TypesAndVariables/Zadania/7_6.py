# Zadanie 7.6: sprawdzenie przedziału prędkości podanego w ćwiczeniu.
# Granice należą do przedziału: 40 i 140 dają True, a 158 daje False.

speed = float(input('Enter vehicle speed: '))  # Wczytujemy prędkość pojazdu jako liczbę zmiennoprzecinkową.
speed_is_valid = 40 <= speed <= 140  # Używamy sprytnego w Pythonie łańcuchowego operatora porównania, aby sprawdzić, czy prędkość mieści się w dozwolonym przedziale od 40 do 140 włącznie.
print(f'Speed is valid: {speed_is_valid}')  # Wyświetlamy wynik logiczny (True/False) określający, czy prędkość jest prawidłowa.