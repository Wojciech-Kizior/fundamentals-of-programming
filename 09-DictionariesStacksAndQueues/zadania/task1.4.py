# Zadanie 1.4: modyfikuje i wyświetla słownik zawierający różne typy wartości (w tym listę i zagnieżdżony słownik).

person = {  # Tworzy słownik 'person' opisujący osobę.
    "name": "Marek",  # Imię jako tekst (str).
    "surname": "Banach",  # Nazwisko jako tekst (str).
    "age": 25,  # Wiek jako liczba całkowita (int).
    "hobby": ["swimming", "excursions"],  # Wartość to LISTA tekstów (list).
    "married": True,  # Wartość logiczna (bool) określająca stan cywilny.
    "phone": {"landline": "123444321", "mobile": "777888999"}  # Zagnieżdżony SŁOWNIK (dict) z numerami telefonów.
}

print('Name:', person["name"])  # Wyświetla wartość spod klucza "name".
print('Hobby:', person["hobby"])  # Wyświetla całą listę przypisaną do klucza "hobby".
print('Full dictionary:', person)  # Wyświetla cały słownik w surowej postaci.

person["surname"] = "Nowak"  # Nadpisuje istniejącą wartość pod kluczem "surname" nowym nazwiskiem.
person["married"] = not person["married"]  # Odwraca wartość logiczną (not True daje False) i zapisuje ją pod kluczem "married".
person["gender"] = "male"  # Dodaje do słownika nowy klucz "gender" z wartością "male".
person["hobby"].append("bicycle")  # Dopisuje element "bicycle" na koniec listy znajdującej się pod kluczem "hobby".
person["phone"]["work"] = "313131444"  # Dodaje nowy klucz "work" do zagnieżdżonego słownika pod kluczem "phone".

print('Full dictionary (updated):')  # Wyświetla nagłówek przed wypisaniem zaktualizowanego słownika.
for key, value in person.items():  # Iteruje przez wszystkie pary klucz-wartość w słowniku 'person'.
    print(f"{key} : {value}")  # Wyświetla zaktualizowane wpisy w formacie 'klucz : wartość'.
