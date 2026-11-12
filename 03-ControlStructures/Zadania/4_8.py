# Zadanie 4.8: obliczenie ułamków 1/2, 1/3, ..., 1/10.
# Pokazujemy również 1/1, ponieważ taki pierwszy wiersz zawiera przykładowy wynik w poleceniu.

for i in range(1, 11):  # Pętla for z funkcją range(1, 11) generuje kolejno liczby od 1 do 10 włącznie (górna granica 11 jest wyłączona).
    print(f"1/{i} = {1 / i}")  # Używamy f-stringa, aby sformatować i wyświetlić działanie dzielenia 1 przez aktualną wartość zmiennej sterującej 'i' oraz otrzymać wynik zmiennoprzecinkowy.