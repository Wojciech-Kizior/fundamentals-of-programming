# Zadanie 6.18: położenie punktu na płaszczyźnie.

x = float(input('x = '))  # Dane: współrzędna x
y = float(input('y = '))  # Dane: współrzędna y

if x == 0 and y == 0:
    location = 'the origin (0,0)'  # Wynik: początek układu
elif y == 0:
    location = 'the x-axis'        # Wynik: oś x
elif x == 0:
    location = 'the y-axis'        # Wynik: oś y
elif x > 0 and y > 0:
    location = 'the first quadrant'     # Wynik: I ćwiartka
elif x < 0 and y > 0:
    location = 'the second quadrant'    # Wynik: II ćwiartka
elif x < 0 and y < 0:
    location = 'the third quadrant'     # Wynik: III ćwiartka
else:
    location = 'the fourth quadrant'    # Wynik: IV ćwiartka

print(f'Point P({x:g},{y:g}) is in {location} of the coordinate system')