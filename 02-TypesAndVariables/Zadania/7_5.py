# Zadanie 7.5: sprawdzenie początku numeru rejestracyjnego.
car_number = input('Enter car registration number: ').strip().upper()  # Wczytujemy numer, usuwamy spacje z brzegu i zamieniamy litery na wielkie, żeby ułatwić porównanie.
is_krakow = car_number[0:2] == 'KR' or car_number[0:2] == 'KK'  # Sprawdzamy za pomocą wycinka [0:2], czy pierwsze dwa znaki to 'KR' lub 'KK'.
print(f'Car is from Krakow: {is_krakow}')  # Wyświetlamy wynik logiczny (True/False) w zależności od tego, czy warunek został spełniony.