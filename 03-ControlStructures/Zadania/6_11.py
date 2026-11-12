# Zadanie 6.11: sprawdzenie, czy cena spadła o co najmniej 10%.

current_price = 140  # Definiujemy obecną cenę produktu (wartość numeryczna).
previous_price = 200  # Definiujemy poprzednią (wcześniejszą) cenę tego samego produktu.
reduction_percent = (previous_price - current_price) / previous_price * 100  # Obliczamy procentowy spadek ceny: różnicę dzielimy przez cenę początkową i mnożymy przez 100.
print(f'Current product price: {current_price:.2f}')  # Wyświetlamy obecną cenę produktu sformatowaną do dwóch miejsc po przecinku (np. 140.00).
print(f'Previous product price: {previous_price:.2f}')  # Wyświetlamy poprzednią cenę w tym samym czytelnym formacie z dwoma miejscami po przecinku.
if reduction_percent >= 10:  # Sprawdzamy za pomocą instrukcji warunkowej, czy wyliczony procent obniżki wynosi co najmniej 10%.
    print('Buy the product!!')  # Wyświetlamy komunikat zachęcający do zakupu, gdy warunek obniżki został spełniony.
    print(f'Product price reduced by {reduction_percent:g}%')  # Pokazujemy dokładną wielkość spadku ceny; modyfikator :g automatycznie usuwa zbędne zerowe cyfry po kropce.