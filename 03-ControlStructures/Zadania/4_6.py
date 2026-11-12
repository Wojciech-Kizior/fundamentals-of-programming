# Zadanie 4.6: suma liczb całkowitych od 5 do 10 włącznie.

total = 0  # Inicjalizujemy zmienną akumulatora wartością 0, w której będziemy sumować kolejne liczby.
for i in range(5, 11):  # Pętla for z funkcją range(5, 11) generuje sekwencję liczb całkowitych od 5 do 10 włącznie (górna granica 11 nie jest już wliczana do zakresu).
    total += i  # Dodajemy bieżącą wartość zmiennej sterującej 'i' do dotychczasowej sumy (zapis jest skrótem od: total = total + i).
print(f"Sum is {total}")  # Wyświetlamy ostateczną, obliczoną sumę wszystkich liczb z przedziału (wynik to 45).