# Zadanie 3.4: zamienia liczbę dziesiętną na zapis binarny (dwójkowy) przy użyciu stosu.

import queue  # Importuje moduł 'queue' do obsługi stosu LIFO.

def decimal_to_binary(number):  # Definiuje funkcję konwertującą liczbę naturalną 'number' na system dwójkowy.
    stack = queue.LifoQueue()  # Tworzy stos do przechowywania reszt z dzielenia przez 2.
    while number > 0:  # Powtarza dzielenie tak długo, jak liczba jest większa od zera.
        remainder = number % 2  # Oblicza resztę z dzielenia przez 2 (cyfra binarna: 0 lub 1).
        stack.put(remainder)  # Odkłada resztę na stos (pierwsza reszta to najmniej znaczący bit, trafi na dno stosu).
        number = number // 2  # Wykonuje dzielenie całkowite przez 2, odrzucając część ułamkową.

    binary = ""  # Tworzy pusty ciąg tekstowy na wynikową liczbę binarną.
    while not stack.empty():  # Dopóki na stosie znajdują się zapisane cyfry:
        binary += str(stack.get())  # Zdejmuje cyfry ze stosu (od końca do początku) i dopisuje je jako tekst do wyniku.
    return binary  # Zwraca gotowy zapis binarny liczby.

n = 18  # Przykładowa liczba dziesiętna do przeliczenia.
print('Natural number:', n)  # Wyświetla wejściową liczbę dziesiętną.
print('Binary number:', decimal_to_binary(n))  # Wyświetla wynik przeliczenia na system dwójkowy (10010).
