# Zadanie 4.4: wyświetla zawartość pliku po 5 linii naraz, czekając na naciśnięcie Enter po każdej partii.

with open('it_company.csv', 'r') as file:  # Otwiera plik it_company.csv w trybie do odczytu ('r').
    lines = file.readlines()  # Wczytuje wszystkie wiersze pliku naraz i zapisuje je jako listę stringów.

i = 0  # Ustawia indeks początkowy na 0 (pierwszy element listy).
while i < len(lines):  # Wykonuje pętlę dopóki indeks 'i' jest mniejszy od całkowitej liczby linii w pliku.
    print(lines[i], end="")  # Wypisuje bieżącą linię bez dodawania dodatkowego znaku nowej linii.
    i += 1  # Zwiększa indeks o 1, przechodząc do kolejnej linii.
    if i % 5 == 0:  # Sprawdza resztę z dzielenia przez 5 (uruchamia się co 5 wyświetlonych wierszy: 5, 10, 15...).
        input('Press Enter key...')  # Zatrzymuje program i czeka, aż użytkownik naciśnie Enter.

print()  # Wypisuje pustą linię na samym końcu działania programu.
