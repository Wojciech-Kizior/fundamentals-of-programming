# Zadanie 4.9: tworzy dwa obiekty pracowników klasy C i wyświetla ich tekstową reprezentację.

from employee_c import C  # Importuje klasę C (reprezentującą pracownika) z pliku modułu 'employee_c.py'.

e1 = C("Anna", "May", 17, 7)  # Tworzy obiekt pierwszego pracownika (imię, nazwisko, wiek 17, staż pracy 7 lat).
print(e1)  # Wyświetla tekstową reprezentację pracownika e1 (dla wieku < 18 używane są małe litery).

e2 = C("George", "Brown", 21, 4)  # Tworzy obiekt drugiego pracownika (imię, nazwisko, wiek 21, staż pracy 4 lata).
print(e2)  # Wyświetla tekstową reprezentację pracownika e2 (dla wieku >= 18 używane są wielkie litery).
