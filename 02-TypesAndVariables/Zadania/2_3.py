# Zadanie 2.3: sprawdzenie typów danych funkcją type().
# int to liczba całkowita, float to liczba z częścią ułamkową, str to tekst, bool to prawda lub fałsz.

print(type(50))  # Sprawdza typ liczby 50 – wynik to `<class 'int'>` (liczba całkowita).
print(type(149.17))  # Sprawdza typ liczby z kropką – wynik to `<class 'float'>` (liczba zmiennoprzecinkowa).
print(type(4 * 7))  # Mnożenie dwóch liczb całkowitych daje wynik typu `int`.
print(type(4.0 * 7))  # Użycie liczby z kropką (float) w mnożeniu sprawia, że wynik ma typ `float`.
print(type("Krakow University of Economics"))  # Tekst w cudzysłowie ma typ `<class 'str'>` (tekst).
print(type(True))  # Wartość logiczna True ma typ `<class 'bool'>`.
print(type(2 > 5))  # Wynik porównania to False, a jego typ to również `bool`.