# Zadanie 4.4: tworzy obiekt e-booka, otwiera go, zmienia strony i sprawdza blokadę zmiany strony po zamknięciu książki.

from ebook import EBook  # Importuje klasę EBook z pliku modułu 'ebook.py'.

book = EBook("Dune", "Frank Herbert", 412)  # Tworzy obiekt e-booka z tytułem, autorem i liczbą stron (412).
book.open()  # Otwiera e-booka, umożliwiając jego czytanie i zmianę stron.
book.show_status()  # Wyświetla aktualny status książki (tytuł, autor, liczba stron, bieżąca strona).
book.next_page()  # Przechodzi o jedną stronę do przodu (na stronę 2).
book.next_page()  # Przechodzi o kolejną stronę do przodu (na stronę 3).
book.show_status()  # Wyświetla zaktualizowany status (bieżąca strona: 3).
book.close()  # Zamyka e-booka.
book.next_page()  # Próbuje przejść do następnej strony przy zamkniętej książce (nie powinno zadziałać, wyświetli ostrzeżenie).
