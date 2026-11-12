# Zadanie 6.12: rabat 25% na każdą sztukę ponad pierwsze dwie.

number_of_products = int(input('Number of products purchased: '))  # Pobieramy od użytkownika liczbę zakupionych sztuk i konwertujemy ją na liczbę całkowitą (int).
product_price = float(input('Product price: '))  # Pobieramy jednostkową cenę produktu jako liczbę zmiennoprzecinkową (float).
if number_of_products < 0 or product_price < 0:  # Sprawdzamy za pomocą operatora logicznego or, czy podana liczba sztuk lub cena jest ujemna.
    print('Number of products and price cannot be negative.')  # Informujemy o błędnych danych wejściowych, jeśli któreś z nich jest mniejsze od zera.
elif number_of_products <= 2:  # Sprawdzamy, czy liczba kupionych produktów wynosi 2 lub mniej (brak kwalifikacji do rabatu ilościowego).
    amount_to_pay = number_of_products * product_price  # Obliczamy całkowitą kwotę do zapłaty mnożąc liczbę sztuk przez pełną cenę jednostkową.
    print(f'Amount to pay: {amount_to_pay:.2f}')  # Wyświetlamy ostateczną kwotę sformatowaną do dwóch miejsc po przecinku.
else:  # Klauzula else obsługuje przypadek zakupu większej liczby produktów (minimum 3 sztuki).
    amount_to_pay = 2 * product_price + (number_of_products - 2) * product_price * 0.75  # Liczymy koszt: pierwsze 2 sztuki w pełnej cenie, a nadwyżka (number_of_products - 2) z 25% rabatu (płacimy 75% ceny, czyli mnożymy przez 0.75).
    print(f'Amount to pay: {amount_to_pay:.2f}')  # Wyświetlamy końcową kwotę do zapłaty z dwoma miejscami po przecinku (np. dla 5 sztuk po 40 otrzymamy wynik 170.00).