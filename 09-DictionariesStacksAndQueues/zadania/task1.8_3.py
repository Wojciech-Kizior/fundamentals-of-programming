# Zadanie 1.8: oblicza sumę cennika, nakłada 10% rabatu na każdy produkt i wypisuje nową sumę.

price_list = {  # Tworzy słownik 'price_list' z nazwą artykułu i jego ceną.
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
}

print('BEFORE DISCOUNT')  # Wyświetla nagłówek sekcji cen przed obniżką.
total_before = 0  # Tworzy licznik sumy cen przed rabatem.
for item, price in price_list.items():  # Przechodzi przez wszystkie pozycje i ceny w cenniku.
    print(f'{item}: {price}')  # Wyświetla nazwę produktu oraz jego cenę początkową.
    total_before += price  # Dodaje cenę produktu do sumy przed rabatem.
print('Total before:', round(total_before, 2))  # Wyświetla łączną kwotę przed rabatem zaokrągloną do 2 miejsc po przecinku.

for item in price_list:  # Przechodzi po kluczach (nazwach produktów) w słowniku 'price_list'.
    price_list[item] = round(price_list[item] * 0.9, 2)  # Obniża cenę o 10% (mnoży przez 0.9), zaokrągla do 2 miejsc i nadpisuje wartość w słowniku.

print('AFTER 10% DISCOUNT')  # Wyświetla nagłówek sekcji cen po 10% rabacie.
total_after = 0  # Tworzy licznik sumy cen po rabacie.
for item, price in price_list.items():  # Iteruje przez zaktualizowane pozycje w słowniku.
    print(f'{item}: {price}')  # Wyświetla produkt oraz jego nową cenę po rabacie.
    total_after += price  # Dodaje nową cenę do sumy po rabacie.
print('Total after:', round(total_after, 2))  # Wyświetla łączną kwotę po rabacie zaokrągloną do 2 miejsc po przecinku.
