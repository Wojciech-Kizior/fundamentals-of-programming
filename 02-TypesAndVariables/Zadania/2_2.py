# Zadanie 2.2: liczba operatorów, liczba argumentów i wartości wyrażeń.
# Argumenty oznaczają tutaj wystąpienia liczb lub wartości logicznych w danym wyrażeniu.
# Liczymy operatory wewnątrz wyrażeń, bez otaczającego je wywołania print().

print(3 * 2 + 1)  # 2 operatory (*, +) i 3 liczby; najpierw mnoży, potem dodaje, wynik: 7.
print(5 + 10 * 5)  # 2 operatory (+, *) i 3 liczby; najpierw wykonuje mnożenie, wynik: 55.
print(4 + 4 / 2 ** 2)  # 3 operatory (+, /, **); kolejno: potęga, dzielenie, dodawanie, wynik: 5.0.
print(4 % 3 % 2 % 1)  # 3 operatory reszty (%); liczy po kolei od lewej, wynik: 0.
print(1 + 2 % 3 ** 4 * 5)  # 4 operatory i 5 liczb; wykonuje działania według kolejności, wynik: 11.
print(True != False)  # 1 operator (!=) sprawdza, czy wartości są różne; wynik: True (prawda).