# Zadanie 8.2: pole i obwód koła.
# Przybliżenie pi = 3.14 jest takie jak w przykładowych wynikach zadania.
# Przykłady: r = 1 -> pole 3.14, obwód 6.28; r = 3 -> pole 28.26, obwód 18.84.

radius = float(input('Enter circle radius: '))  # Wczytujemy promień koła jako liczbę zmiennoprzecinkową.
pi = 3.14  # Definiujemy przybliżenie liczby pi zgodnie z wymaganiami zadania.
area = pi * radius ** 2  # Obliczamy pole koła ze wzoru: pi * r^2.
circumference = 2 * pi * radius  # Obliczamy obwód koła ze wzoru: 2 * pi * r.
print(f'Area: {area:.2f}')  # Wyświetlamy pole zaokrąglone do dwóch miejsc po kropce dziesiętnej.
print(f'Circumference: {circumference:.2f}')  # Wyświetlamy obwód zaokrąglony do dwóch miejsc po kropce.