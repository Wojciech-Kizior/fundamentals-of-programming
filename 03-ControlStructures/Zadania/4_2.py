# Zadanie 4.2: przechodzenie po znakach tekstu i liczbach z range().

city = "Krakow"  # Przypisujemy do zmiennej city przykładowy ciąg znaków (tekst).
for char in city:  # Pętla for iteruje po kolei przez każdy znak (literę) zawarty w łańcuchu tekstowym.
    print(char)  # Wyświetlamy aktualnie pobrany znak w osobnej linii.

for i in range(5):  # Pętla for z funkcją range(5) generuje sekwencję liczb od 0 do 4 włącznie (górna granica 5 nie jest już dołączana do zakresu).
    print(i)  # Wyświetlamy aktualną wartość zmiennej sterującej i w każdej iteracji.