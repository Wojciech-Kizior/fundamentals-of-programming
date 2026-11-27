# Zadanie 2.5: tworzy listę zakupów na podstawie nazw produktów wpisywanych z klawiatury.

shopping_list = 'shopping_list.txt'  # Nazwa pliku, w którym przechowywana będzie lista zakupów.

def add_product(file_name, product_name):  # Definiuje funkcję dopisującą pojedynczy produkt do wskazanego pliku.
    with open(file_name, 'a') as file:  # Otwiera plik w trybie dopisywania ('a' = append) — dodaje dane na końcu bez kasowania poprzednich.
        file.write(product_name + '\n')  # Zapisuje nazwę produktu oraz znak nowej linii (\n).

product = ""  # Inicjuje zmienną 'product' pustym tekstem przed rozpoczęciem pętli.
while product != "0":  # Powtarza pętlę tak długo, jak wpisana wartość jest różna od "0".
    product = input('Enter product name (0 stops): ')  # Pobiera nazwę produktu wpisaną przez użytkownika z klawiatury.
    if product == '0':  # Sprawdza, czy użytkownik wpisał '0', aby zakończyć program.
        break  # Natychmiast przerywa działanie pętli while.
    else:  # W przeciwnym razie (gdy wpisano nazwę produktu):
        add_product(shopping_list, product)  # Wywołuje funkcję, która dopisuje podany produkt do pliku tekstowego.
