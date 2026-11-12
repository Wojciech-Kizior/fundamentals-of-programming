# Zadanie 2.5: kwartał roku na podstawie numeru miesiąca.
# Przykłady: miesiąc 12 -> kwartał 4; 10 -> 4; 9 -> 3; 1 -> 1.

month = int(input('Enter month number (1..12): '))  # Wczytujemy numer miesiąca podany przez użytkownika i konwertujemy go na liczbę całkowitą.
quarter = 0  # Inicjalizujemy zmienną quarter wartością 0, która posłuży jako wskaźnik poprawności wyboru.
if month < 1 or month > 12:  # Sprawdzamy za pomocą operatora logicznego 'or', czy wpisana wartość wykracza poza poprawny zakres od 1 do 12.
    print('Incorrect month number')  # Informujemy użytkownika o podaniu błędnego numeru miesiąca.
elif month >= 10:  # Sprawdzamy za pomocą elif, czy miesiąc to 10, 11 lub 12 (należące do czwartego kwartału).
    quarter = 4  # Przypisujemy numer 4 dla czwartego kwartału.
elif month >= 7:  # Sprawdzamy kolejne warunki w dół: czy miesiąc mieści się w przedziału 7-9 (trzeci kwartał).
    quarter = 3  # Przypisujemy numer 3 dla trzeciego kwartału.
elif month >= 4:  # Sprawdzamy, czy miesiąc należy do przedziału 4-6 (drugi kwartał).
    quarter = 2  # Przypisujemy numer 2 dla drugiego kwartału.
else:  # Klauzula else obsługuje wszystkie pozostałe poprawne miesiące z przedziału 1-3.
    quarter = 1  # Przypisujemy numer 1 dla pierwszego kwartału.
if quarter > 0:  # Sprawdzamy, czy udało się ustalić prawidłowy kwartał (czy zmienna quarter została zmieniona na wartość większą od 0).
    print(f'Month {month} is in quarter {quarter}')  # Wyświetlamy czytelny komunikat łączący wpisany numer miesiąca i wyznaczony kwartał.