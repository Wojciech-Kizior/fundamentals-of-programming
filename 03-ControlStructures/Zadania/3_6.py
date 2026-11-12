# Zadanie 3.6: sprawdzenie numeru dnia w miesiącu; luty ma tutaj 28 dni.
# Przykłady: miesiąc 3 i dzień 17 -> poprawny; 9 i 31 -> błędny; 2 i 30 -> błędny.

month = int(input('Enter month number (1..12): '))  # Wczytujemy numer miesiąca podany przez użytkownika i konwertujemy tekst na liczbę całkowitą.
day = int(input('Enter the day number of the month: '))  # Wczytujemy numer dnia miesiąca.
day_ok = False  # Inicjalizujemy zmienną logiczną wartością False, zakładając wstępnie, że podana data jest niepoprawna.
if month == 1 or month == 3 or month == 5 or month == 7 or month == 8 or month == 10 or month == 12:  # Sprawdzamy za pomocą operatora 'or', czy miesiąc należy do grupy miesięcy mających 31 dni.
    if day >= 1 and day <= 31:  # Weryfikujemy za pomocą zagnieżdżonego warunku, czy numer dnia mieści się w zakresie od 1 do 31 włącznie.
        day_ok = True  # Zmieniamy status na True, uznając dzień za poprawny dla tych miesięcy.
elif month == 4 or month == 6 or month == 9 or month == 11:  # Sprawdzamy kolejną grupę miesięcy mających 30 dni.
    if day >= 1 and day <= 30:  # Weryfikujemy, czy numer dnia mieści się w zakresie od 1 do 30.
        day_ok = True  # Uznajemy dzień za poprawny.
elif month == 2:  # Sprawdzamy, czy wybrano luty (miesiąc numer 2).
    if day >= 1 and day <= 28:  # Weryfikujemy, czy numer dnia mieści się w zakresie od 1 do 28 (zgodnie z uproszczeniem pomijającym lata przestępne).
        day_ok = True  # Uznajemy dzień lutego za poprawny.
message = f'Day {day} for the month {month}'  # Przygotowujemy wspólną część komunikatu tekstowego za pomocą f-stringa.
if day_ok:  # Sprawdzamy stan zmiennej logicznej day_ok (czy ma wartość True).
    print(f'{message} is correct')  # Wyświetlamy informację o poprawności wprowadzonej daty.
else:  # Klauzula else obsługuje wszystkie przypadki, w których data została odrzucona jako błędna.
    print(f'{message} is incorrect')  # Wyświetlamy informację o niepoprawności daty.