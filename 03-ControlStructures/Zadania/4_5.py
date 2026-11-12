# Zadanie 4.5: szyfr Cezara przesuwający litery alfabetu angielskiego o jedną pozycję.
# Po z wracamy do a, a po Z do A; spacje i znaki inne niż litery A-Z oraz a-z pozostają bez zmian.

plain_text = "The early bird catches the worm"  # Definiujemy przykładowe zdanie (tekst jawny), które chcemy zaszyfrować.
encrypted_text = ""  # Inicjalizujemy pusty ciąg znaków, w którym będziemy gromadzić zaszyfrowaną wiadomość.
for char in plain_text:  # Pętla for iteruje po kolei przez każdy pojedynczy znak w oryginalnym zdaniu.
    code = ord(char)  # Pobieramy numeryczną wartość Unicode dla aktualnego znaku za pomocą funkcji ord().
    if "a" <= char <= "z" or "A" <= char <= "Z":  # Sprawdzamy za pomocą operatorów porównania i 'or', czy znak jest małą lub wielką literą alfabetu angielskiego.
        if char == "z":  # Specjalny przypadek dla ostatniej małej litery alfabetu ('z').
            code = ord("a")  # Zawijamy alfabet z powrotem do początku, czyli do małej litery 'a'.
        elif char == "Z":  # Specjalny przypadek dla ostatniej wielkiej litery alfabetu ('Z').
            code = ord("A")  # Zawijamy alfabet z powrotem do początku dla wielkich liter, czyli do 'A'.
        else:  # Klauzula else obsługuje wszystkie pozostałe litery, które mieszczą się przed końcem alfabetu.
            code += 1  # Zwiększamy kod Unicode znaku o 1, co przesuwa literę o jedną pozycję do przodu w alfabecie.
        encrypted_char = chr(code)  # Konwertujemy zmieniony kod numeryczny z powrotem na znak tekstowy za pomocą funkcji chr().
    else:  # Klauzula else obsługuje spacje, znaki interpunkcyjne oraz wszelkie inne znaki spoza alfabetu łacińskiego.
        encrypted_char = char  # Pozostawiamy taki znak w niezmienionej formie.
    encrypted_text += encrypted_char  # Dopisujemy przetworzony znak (zaszyfrowany lub nietknięty) do końcowego tekstu.
print(plain_text)  # Wyświetlamy oryginalne zdanie w konsoli.
print(encrypted_text)  # Wyświetlamy zaszyfrowane zdanie: Uif fbsmz cjse dbudift uif xpsn.