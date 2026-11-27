# Zadanie 1.3: tworzy słownik opisujący telefon komórkowy i wyświetla jego zawartość.

mobile = {  # Tworzy słownik 'mobile' przechowujący pary klucz: wartość opisujące telefon.
    "OS": "iOS",  # Klucz "OS" z wartością tekstową "iOS".
    "brand": "Apple",  # Klucz "brand" z wartością tekstową "Apple".
    "model": "iPhone 17",  # Klucz "model" z wartością tekstową "iPhone 17".
    "storage": "256GB",  # Klucz "storage" z wartością tekstową "256GB".
    "price": 4000,  # Klucz "price" z wartością liczbową 4000 (int).
    "color": "black"  # Klucz "color" z wartością tekstową "black".
}
for key, value in mobile.items():  # Przechodzi kolejno przez wszystkie pary (klucz, wartość) w słowniku.
    print(f"{key} : {value}")  # Wyświetla każdy klucz i przypisaną do niego wartość w formacie 'klucz : wartość'.
