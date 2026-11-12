# Zadanie 2.1: przykład wyboru jednej z kilku możliwości za pomocą elif.

number = 0  # Zapisujemy przykładową liczbę w zmiennej; można ją zmienić na dodatnią lub ujemną, aby sprawdzić inne gałęzie.
if number > 0:  # Sprawdzamy pierwszy warunek za pomocą if: czy liczba jest większa od zera (dodatnia).
    print('The number is positive')  # Wykonujemy tę instrukcję, jeśli pierwszy warunek jest prawdziwy.
elif number < 0:  # Sprawdzamy drugi warunek za pomocą elif tylko wtedy, gdy poprzedni warunek okazał się fałszywy.
    print('The number is negative')  # Wyświetlamy komunikat dla liczby ujemnej.
else:  # Klauzula else przechwytuje wszystkie pozostałe przypadki, czyli sytuację, w której żaden wcześniejszy warunek nie został spełniony.
    print('The number is zero')  # Wyświetlamy komunikat dla liczby równej 0.