# Zadanie 6.15: sprawdzenie 13 cyfr i prefiksu numeru artykułu.
# Zgodnie z ćwiczeniem sprawdzamy format, bez obliczania cyfry kontrolnej EAN-13.
# Prefiks 590 sprawdzamy według polecenia; sam prefiks nie gwarantuje kraju produkcji.

article_number = input('Enter EAN-13 article number: ')  # Dane: pobrany tekst

if len(article_number) == 13 and article_number.isascii() and article_number.isdigit():
    print('Article number is correct')             # Wynik: poprawny format
    if article_number[0:3] == '590':
        print('Article manufactured in Poland')    # Wynik: prefiks 590 (Polska)
else:
    print('Incorrect article number')              # Wynik: błąd formatu