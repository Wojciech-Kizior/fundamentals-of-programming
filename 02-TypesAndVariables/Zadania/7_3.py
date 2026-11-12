# Zadanie 7.3: sprawdzenie, czy liczba jest parzysta.
# Przykłady: 24 -> True, 8 -> True, 31 -> False, 5 -> False.

number = int(input('Enter number: '))  # Wczytujemy liczbę całkowitą podaną przez użytkownika z klawiatury.
even = number % 2 == 0  # Używamy operatora modulo (%), żeby obliczyć resztę z dzielenia przez 2 – jeśli wynosi 0, liczba jest parzysta.
print(f'Number is even: {even}')  # Wyświetlamy wynik logiczny (True/False) w zależności od tego, czy warunek został spełniony.