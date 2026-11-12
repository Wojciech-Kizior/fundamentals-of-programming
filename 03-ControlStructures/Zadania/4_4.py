# Zadanie 4.4: dodanie spacji między znakami nazwy uczelni.

university = "Krakow University of Economics"  # Zapisujemy pełną nazwę uczelni w zmiennej tekstowej.
university_expanded = ""  # Inicjalizujemy pusty łańcuch znaków, w którym będziemy budować nową, rozstrzeloną wersję tekstu.
for char in university:  # Pętla for iteruje po kolei przez każdy pojedynczy znak w zmiennej university (wliczając w to również istniejące tam spacje).
    university_expanded = university_expanded + char + " "  # Do dotychczasowego tekstu dopisujemy aktualny znak oraz dodatkową spację.
print(university)  # Wyświetlamy oryginalną, niezmodyfikowaną nazwę uczelni.
print(university_expanded.rstrip())  # Wyświetlamy rozszerzoną nazwę, używając metody rstrip() do usunięcia zbędnej, nadmiarowej spacji dodanej automatycznie na samym końcu pętli.