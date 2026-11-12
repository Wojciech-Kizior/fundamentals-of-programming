# Zadanie 6.24: wzór z gwiazdek, najpierw rosnący, a potem malejący.

for count in range(1, 6):  # Pętla rosnąca od 1 do 5 gwiazdek
    print(('* ' * count).rstrip())  # Wynik: rosnący rząd gwiazdek

for count in range(4, 0, -1):  # Pętla malejąca od 4 do 1 gwiazdki
    print(('* ' * count).rstrip())  # Wynik: malejący rząd gwiazdek