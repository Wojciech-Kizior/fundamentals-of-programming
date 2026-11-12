# Zadanie 5.3: objętość i pole powierzchni prostopadłościanu.
# W treści zamieniono wyniki dla boków 3, 4, 5: poprawna objętość to 60, a pole 94.
# Dla boków 8, 1, 2 poprawna objętość to 16, a pole 52.
# Liczby dziesiętne wpisuj z kropką, np. 2.5.
a = float(input("a="))  # Pytamy o pierwszy bok i od razu zmieniamy tekst na liczbę zmiennoprzecinkową (float).
b = float(input("b="))  # Pytamy o drugi bok i zamieniamy na liczbę.
c = float(input("c="))  # Pytamy o trzeci bok i zamieniamy na liczbę.
volume = a * b * c  # Mnożymy wszystkie trzy boki przez siebie, żeby dostać objętość.
surface_area = 2 * (a * b + a * c + b * c)  # Liczymy pole powierzchni wszystkich ścian i mnożymy sumę przez 2.
print(f"The volume of the cuboid is {volume}")  # Pokazujemy wynik objętości.
print(f"The surface area of the cuboid is {surface_area}")  # Pokazujemy wynik pola powierzchni.