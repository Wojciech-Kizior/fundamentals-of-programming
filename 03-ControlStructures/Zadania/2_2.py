# Zadanie 2.2: opis rozmiaru ubrania.

size = input('Enter size symbol: ').strip().upper()  # Wczytujemy symbol rozmiaru, usuwamy zbędne spacje z brzegów i zamieniamy wszystkie litery na wielkie.
if size == 'S':  # Sprawdzamy za pomocą instrukcji if, czy podany symbol to 'S' (Small).
    print('S: Small size')  # Wyświetlamy pełny opis dla małego rozmiaru.
elif size == 'M':  # Sprawdzamy kolejną możliwość za pomocą elif, czy wpisano 'M' (Medium).
    print('M: Medium size')  # Wyświetlamy opis dla średniego rozmiaru.
elif size == 'L':  # Sprawdzamy za pomocą kolejnego elif, czy wpisano 'L' (Large).
    print('L: Large size')  # Wyświetlamy opis dla dużego rozmiaru.
elif size == 'XL':  # Sprawdzamy, czy podano rozmiar 'XL' (Extra Large).
    print('XL: Extra large size')  # Wyświetlamy opis dla bardzo dużego rozmiaru.
else:  # Klauzula else przechwytuje wszystkie inne wartości wpisane przez użytkownika.
    print('Incorrect symbol')  # Informujemy, że podany symbol rozmiaru jest nieprawidłowy.