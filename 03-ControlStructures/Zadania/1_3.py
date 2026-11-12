# Zadanie 1.3: sprawdzenie przekroczenia limitu podanego w ćwiczeniu.

speed_limit = 140  # Zapisujemy dozwolony limit prędkości (140 km/h) przyjęty w treści zadania.
car_speed = int(input('Enter car speed (km/h): '))  # Pobieramy prędkość pojazdu od użytkownika i zamieniamy wpisany tekst na liczbę całkowitą.
if car_speed > speed_limit:  # Sprawdzamy za pomocą operatora >, czy zmierzona prędkość samochodu przekracza ustalony limit.
    print(f'Your speed is {car_speed}km/h')  # Wyświetlamy aktualną prędkość kierowcy tylko wtedy, gdy warunek przekroczenia jest prawdziwy.
    print('Warning: speed limit exceeded!!')  # Wyświetlamy ostrzeżenie o przekroczeniu prędkości, gdy kierowca jechał za szybko.