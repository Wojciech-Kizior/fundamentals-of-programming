# Zadanie 3.3: sprawdza za pomocą stosu, czy nawiasy w wyrażeniu są poprawnie domknięte i zagnieżdżone.

import queue  # Importuje moduł 'queue' do obsługi stosu LIFO.

def brackets_ok(expression):  # Definiuje funkcję sprawdzającą poprawność nawiasów w przekazanym wyrażeniu tekstowym.
    stack = queue.LifoQueue()  # Tworzy pusty stos do zapamiętywania otwartych nawiasów.
    opening = "({["  # Zbiór wszystkich obsługiwanych nawiasów otwierających.
    closing = ")}]"  # Zbiór wszystkich obsługiwanych nawiasów zamykających.
    pairs = {")": "(", "}": "{", "]": "["}  # Słownik mapujący każdy nawias zamykający na odpowiadający mu nawias otwierający.

    for char in expression:  # Przechodzi znak po znaku przez całe badane wyrażenie.
        if char in opening:  # Jeśli bieżący znak jest nawiasem otwierającym:
            stack.put(char)  # Odkłada go na stos, czekając na jego późniejsze zamknięcie.
        elif char in closing:  # Jeśli bieżący znak jest nawiasem zamykającym:
            if stack.empty():  # Sprawdza, czy stos jest pusty (brak pasującego nawiasu otwierającego przed nim).
                return False  # Jeśli stos jest pusty, nawias zamykający pojawił się bez otwarcia – zwraca False.
            top = stack.get()  # Zdejmuje ze stosu ostatnio otwarty nawias.
            if top != pairs[char]:  # Sprawdza, czy zdjęty nawias otwierający pasuje typem do bieżącego zamykającego.
                return False  # Jeśli typy nawiasów się nie zgadzają (np. '[' i ')'), zwraca False.

    return stack.empty()  # Na samym końcu stos musi być pusty – jeśli coś zostało, jakiś nawias nie został zamknięty.

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"  # Poprawne wyrażenie (wszystkie nawiasy domknięte we właściwej kolejności).
expression2 = "[(2+3]/4)"  # Błędne wyrażenie (nawias '[' zamknięty przez ']').
expression3 = "(2-3*4+(5/6)"  # Błędne wyrażenie (brakuje jednego nawiasu zamykającego ')').

print(f'{expression1}: {brackets_ok(expression1)}')  # Sprawdza i wypisuje wynik dla pierwszego wyrażenia (True).
print(f'{expression2}: {brackets_ok(expression2)}')  # Sprawdza i wypisuje wynik dla drugiego wyrażenia (False).
print(f'{expression3}: {brackets_ok(expression3)}')  # Sprawdza i wypisuje wynik dla trzeciego wyrażenia (False).
