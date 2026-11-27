# Zadanie 5.13: kalkulator Odwrotnej Notacji Polskiej (ONP / RPN) wykorzystujący stos.

import queue  # Importuje moduł 'queue' do obsługi stosu LIFO.

stack = queue.LifoQueue()  # Tworzy stos przechowujący liczby (operandy) oraz wyniki pośrednie.

while True:  # Uruchamia nieskończoną pętlę pobierającą kolejne elementy wyrażenia RPN.
    value = input('Enter number, operator or = : ')  # Pobiera od użytkownika liczbę, operator (+, -, *, /) lub znak '='.

    if value == '=':  # Jeśli użytkownik wpisał znak równości:
        result = stack.get()  # Zdejmuje ze szczytu stosu ostateczny wynik obliczeń.
        print('Result:', result)  # Wyświetla wynik na ekranie.
        break  # Kończy działanie pętli i programu.
    elif value in ['+', '-', '*', '/']:  # Jeśli użytkownik wpisał jeden z czterech operatorów arytmetycznych:
        b = stack.get()  # Zdejmuje ze stosu DRUGĄ liczbę (dodaną później – ważne przy odejmowaniu i dzieleniu!).
        a = stack.get()  # Zdejmuje ze stosu PIERWSZĄ liczbę (dodaną wcześniej).
        if value == '+':  # Wykonuje dodawanie:
            res = a + b
        elif value == '-':  # Wykonuje odejmowanie (pierwsza minus druga):
            res = a - b
        elif value == '*':  # Wykonuje mnożenie:
            res = a * b
        else:  # Wykonuje dzielenie (pierwsza przez drugą):
            res = a / b
        stack.put(res)  # Odkłada obliczony wynik z powrotem na stos do dalszych obliczeń.
    else:  # Jeśli wpisana wartość nie jest operatorem ani '=' (zakładamy, że to liczba):
        stack.put(float(value))  # Zamienia tekst na liczbę zmiennoprzecinkową (float) i odkłada ją na stos.
