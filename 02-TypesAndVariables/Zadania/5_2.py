# Zadanie 5.2: objętość i pole powierzchni sześcianu.
# Sprawdź bok 4: objętość 64, pole 96; bok 7: objętość 343, pole 294.
cube_side_string = input("Enter cube side: ")  # Pytamy użytkownika o bok (input zawsze daje tekst).
cube_side = int(cube_side_string)  # Zamieniamy ten tekst na zwykłą liczbę całkowitą, żeby móc liczyć.
cube_volume = cube_side ** 3  # Liczymy objętość sześcianu (bok do potęgi 3).
cube_surface_area = 6 * cube_side ** 2  # Liczymy całkowite pole powierzchni (6 ścian razy kwadrat boku).
print(f"The volume of a cube with side {cube_side} is {cube_volume}")  # Wyświetlamy obliczoną objętość.
print(f"The surface area of a cube with side {cube_side} is {cube_surface_area}")  # Wyświetlamy obliczone pole powierzchni.