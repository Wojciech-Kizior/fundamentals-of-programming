# Zadanie 2.3: zużycie paliwa dla trybów Auto, Manual i Eco.
# Przykłady: M i 200 km -> 18 l; A i 400 km -> 28 l; E i 350 km -> 21 l.

driving_mode = input('Enter driving mode (A/M/E): ').strip().upper()  # Pobieramy symbol trybu jazdy, usuwamy zbędne spacje i zamieniamy litery na wielkie.
distance = int(input('Enter distance in km: '))  # Wczytujemy długość trasy w kilometrach i konwertujemy tekst na liczbę całkowitą.
fuel_consumption = 0  # Inicjalizujemy zmienną spalania na 100 km wartością 0, która posłuży jako wskaźnik poprawności wyboru.
if driving_mode == 'A':  # Sprawdzamy za pomocą instrukcji if, czy wybrano tryb automatyczny ('A').
    fuel_consumption = 7  # Ustawiamy średnie zużycie paliwa na 7 litrów na 100 km dla trybu Auto.
elif driving_mode == 'M':  # Sprawdzamy za pomocą elif, czy wybrano tryb manualny ('M').
    fuel_consumption = 9  # Ustawiamy średnie zużycie paliwa na 9 litrów na 100 km dla trybu Manual.
elif driving_mode == 'E':  # Sprawdzamy za pomocą kolejnego elif, czy wybrano tryb ekonomiczny ('E').
    fuel_consumption = 6  # Ustawiamy średnie zużycie paliwa na 6 litrów na 100 km dla trybu Eco.
else:  # Klauzula else obsługuje każdy inny symbol podany przez użytkownika.
    print('Incorrect driving mode')  # Informujemy użytkownika o podaniu błędnego symbolu trybu jazdy.
if fuel_consumption > 0:  # Sprawdzamy, czy wybrano prawidłowy tryb (czy przypisano spalanie większe od 0), zanim przejdziemy do obliczeń.
    total_consumption = distance / 100 * fuel_consumption  # Obliczamy całkowitą ilość zużytego paliwa na pokonanie zadanej trasy.
    print(f'Total fuel consumption over a distance of {distance} km in driving mode {driving_mode} is {total_consumption:g} liters')  # Wyświetlamy czytelne podsumowanie z wynikami, używając formatowania :g.