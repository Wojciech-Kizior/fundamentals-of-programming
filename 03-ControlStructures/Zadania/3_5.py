# Zadanie 3.5: liczba dni w miesiącu; zgodnie z poleceniem luty ma zawsze 28 dni.

month = int(input('Enter month number (1..12): '))  # Wczytujemy numer miesiąca podany przez użytkownika i konwertujemy tekst na liczbę całkowitą.
days = 0  # Inicjalizujemy zmienną days wartością 0, która posłuży jako wskaźnik poprawności wprowadzonych danych.
if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:  # Sprawdzamy za pomocą operatora 'or', czy miesiąc należy do grupy miesięcy mających 31 dni.
    days = 31  # Przypisujemy liczbę 31 dni dla tych miesięcy.
elif month == 4 or month == 6 or month == 9 or month == 11:  # Sprawdzamy kolejne miesiące, które mają po 30 dni.
    days = 30  # Przypisujemy liczbę 30 dni.
elif month == 2:  # Sprawdzamy, czy wybrano luty (miesiąc numer 2).
    days = 28  # Przyjmujemy stałą liczbę 28 dni dla lutego, zgodnie z uproszczonym założeniem w treści zadania.
else:  # Klauzula else obsługuje wszystkie liczby spoza zakresu 1-12.
    print('Incorrect month number')  # Informujemy o podaniu nieprawidłowego numeru miesiąca.
if days > 0:  # Sprawdzamy, czy udało się ustalić prawidłową liczbę dni (czy zmienna days została zmieniona na wartość większą od zera).
    print(f'Month {month} has {days} days')  # Wyświetlamy podsumowanie z numerem miesiąca oraz przypisaną mu liczbą dni.