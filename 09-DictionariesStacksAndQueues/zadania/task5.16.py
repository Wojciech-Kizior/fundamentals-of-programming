# Zadanie 5.16: wczytuje dane o komputerze z pliku JSON i wyświetla wszystkie pary klucz-wartość.

import json  # Importuje wbudowany moduł 'json' do obsługi plików w formacie JSON.

with open('computer.json', 'r', encoding='utf-8') as file:  # Otwiera plik computer.json do odczytu z kodowaniem UTF-8.
    data = json.load(file)  # Parsuje zawartość pliku JSON i zamienia ją na słownik Pythona (dict).

for key, value in data.items():  # Przechodzi kolejno przez wszystkie klucze i wartości we wczytanym słowniku.
    print(key, ':', value)  # Wyświetla nazwę właściwości oraz przypisaną do niej wartość.
