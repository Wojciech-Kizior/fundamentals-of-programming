# Zadanie 6.3: liczba świecących żarówek zależna od dwóch włączników.

light_switch1 = False  # Inicjalizujemy pierwszy włącznik jako wyłączony (False); zmiana na True spowoduje zapalenie jednej żarówki.
light_switch2 = False  # Inicjalizujemy drugi włącznik jako wyłączony (False); True zapala dwie pozostałe żarówki.
bulbs_on = 0  # Inicjalizujemy zmienną licznikową wartością 0, reprezentującą początkową liczbę świecących żarówek.
if light_switch1:  # Sprawdzamy za pomocą instrukcji warunkowej, czy pierwszy włącznik jest włączony (ma wartość True).
    bulbs_on += 1  # Jeśli tak, dodajemy 1 żarówkę do ogólnego licznika (zapis jest skrótem od: bulbs_on = bulbs_on + 1).
if light_switch2:  # Niezależnie od pierwszego warunku sprawdzamy stan drugiego włącznika.
    bulbs_on += 2  # Jeśli drugi włącznik jest aktywny, dodajemy do licznika kolejne 2 żarówki.
print(f'Bulbs on: {bulbs_on}')  # Wyświetlamy ostateczną liczbę aktualnie zapalonych żarówek (wartość mieści się w przedziale od 0 do 3).