# Zadanie 6.13: sprawdzenie zakresu prędkości podanego w ćwiczeniu.

car_speed = float(input('Enter car speed: '))  # Pobiera prędkość od użytkownika i zamienia tekst na liczbę
speed_limit_min = 40                           # Ustawia dolną granicę prędkości
speed_limit_max = 140                          # Ustawia górną granicę prędkości

if car_speed < speed_limit_min or car_speed > speed_limit_max:  # Sprawdza, czy prędkość jest za niska (<40) LUB za wysoka (>140)
    print('Warning: invalid car speed!!')      # Wyświetla ostrzeżenie, jeśli prędkość jest poza zakresem
else:                                          # W przeciwnym razie (gdy prędkość jest w normie)
    print('Speed is OK.')                      # Wyświetla informację, że prędkość jest prawidłowa