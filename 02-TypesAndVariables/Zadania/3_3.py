# Zadanie 3.3: zamiana wartości x i y za pomocą zmiennej pomocniczej z.

x = 7  # Przypisuje początkową wartość 7 do zmiennej x.
y = 34  # Przypisuje początkową wartość 34 do zmiennej y.
z = 0  # Tworzy zmienną pomocniczą z i ustawia ją na 0.
print("Przed zamianą: x =", x, "y =", y)  # Wyświetla wartości x i y przed operacją zamiany.
z = x  # Kopiuje wartość x (czyli 7) do zmiennej pomocniczej z, żeby jej nie zgubić.
x = y  # Nadaje zmiennej x nową wartość, która teraz wynosi tyle co y (34).
y = z  # Nadaje zmiennej y zapamiętaną wcześniej w z wartość x (czyli 7).
print("Po zamianie: x =", x, "y =", y)  # Wyświetla zmienione wartości: x ma 34, a y ma 7.