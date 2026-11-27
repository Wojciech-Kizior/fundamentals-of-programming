# Zadanie 3.4: oblicza łączną kwotę wydanych pieniędzy wyciągniętą z treści pliku za pomocą wyrażeń regularnych.

import re  # Importuje wbudowany moduł 're' do obsługi wyrażeń regularnych (wyszukiwania wzorców w tekście).

email_file = 'report.txt'  # Nazwa pliku z treścią raportu/wiadomości do przeszukania.

with open(email_file, 'r', encoding='utf-8') as file:  # Otwiera plik do odczytu z kodowaniem UTF-8 (obsługującym m.in. znak €).
    email = file.read()  # Wczytuje całą zawartość pliku jako jeden ciąg tekstowy.

# Definiuje wzorzec wyszukiwania (raw string r'...'):
# €     - szuka dosłownego symbolu euro,
# (\d+) - grupa przechwytująca (...) wycinająca jedną lub więcej cyfr (\d+) stojących bezpośrednio po znaku €.
pattern = r'€(\d+)'

amounts = re.findall(pattern, email)  # Znajduje wszystkie dopasowania w tekście i zwraca listę samych kwot jako tekst, np. ['102', '30', '15', '20'].

total = 0  # Tworzy zmienną na sumę wydatków i ustawia ją na 0.
for amount in amounts:  # Przechodzi kolejno przez każdą znalezioną kwotę na liście.
    total += int(amount)  # Zamienia kwotę z tekstu (str) na liczbę całkowitą (int) i dodaje ją do sumy.

print('Total spent:', total)  # Wyświetla końcową sumę wszystkich wydatków.
