# Zadanie 1.7: wyświetla listę produktów z ich ilościami i oblicza łączną liczbę sztuk.

products = {  # Tworzy słownik 'products' z nazwą produktu jako kluczem i liczbą sztuk jako wartością.
    'Laptop': 15,
    'Desktop PC': 10,
    'Monitor': 25,
    'Keyboard': 50,
    'Mouse': 60,
    'External Hard Drive': 30,
    'Printer': 12,
    'Router': 20,
    'USB Flash Drive': 100,
    'Graphics Card': 8
}

total = 0  # Inicjuje zmienną 'total' na 0, aby sumować w niej łączną liczbę produktów.
for product, quantity in products.items():  # Przechodzi kolejno przez każdy produkt i jego ilość w słowniku.
    print(f'{product}: {quantity}')  # Wyświetla nazwę produktu oraz jego ilość.
    total += quantity  # Dodaje ilość bieżącego produktu do łącznej sumy 'total'.

print('Total number of products:', total)  # Wyświetla całkowitą liczbę wszystkich produktów.
