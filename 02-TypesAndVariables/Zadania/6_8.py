# Zadanie 6.8: liczba liter pomiędzy dwiema literami alfabetu A-Z.
# Podaj po jednej literze; przykłady: A i D dają 2, B i M dają 10, K i K dają 0.
first = input("Enter first letter: ").upper()  # Pobieramy pierwszą literę i od razu zamieniamy ją na wielką (np. 'a' -> 'A').
last = input("Enter last letter: ").upper()  # Pobieramy drugą literę i również zamieniamy ją na wielką.
first_letter_code = ord(first)  # Odczytujemy numeryczny kod Unicode pierwszej litery.
last_letter_code = ord(last)  # Odczytujemy numeryczny kod Unicode drugiej litery.
distance = abs(last_letter_code - first_letter_code)  # Liczymy bezwzględną odległość między kodami za pomocą funkcji abs().
number_of_letters = max(0, distance - 1)  # Odejmujemy 1, aby pominąć same litery krańcowe; max() nie pozwala uzyskać liczby ujemnej.
print(f"Between {first} and {last} is {number_of_letters} letters")  # Wyświetlamy ostateczną liczbę liter leżących pomiędzy podanymi znakami.