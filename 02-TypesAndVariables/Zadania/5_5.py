# Zadanie 5.5: cena produktu po obniżce i wartość obniżki.
# Liczby dziesiętne wpisuj z kropką, np. 24.72.
price = float(input("Enter price: "))  # Pytamy o cenę początkową i zamieniamy tekst na liczbę.
discount = float(input("Enter discount %: "))  # Pytamy o wielkość rabatu w procentach.
reduction = price * discount / 100  # Liczymy, ile wynosi kwota obniżki (zamieniając procent na ułamek).
discounted_price = price - reduction  # Odejmujemy obniżkę od początkowej ceny, żeby dostać nową cenę.
print(f"Price before discount: {price:.2f}")  # Wyświetlamy starą cenę zaokrągloną do dwóch miejsc po przecinku.
print(f"Discount: {discount:g}%")  # Pokazujemy procent rabatu (format :g usuwa zbędne zera po kropce).
print(f"Price with discount: {discounted_price:.2f}")  # Wyświetlamy cenę po obniżce z dokładnością do 2 miejsc po przecinku.
print(f"Reduction: {reduction:.2f}")  # Pokazujemy kwotę zaoszczędzonych pieniędzy.