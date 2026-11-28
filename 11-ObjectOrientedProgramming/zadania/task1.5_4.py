# Zadanie 1.5: definiuje klasę Book modelującą książkę (otwieranie, zamykanie, zmiana strony i wyświetlanie informacji).

class Book():  # Definiuje klasę Book reprezentującą książkę.
    def __init__(self,title,author,pages,price):  # Konstruktor przyjmujący tytuł, autora, liczbę stron i cenę książki.
        self.title = title  # Zapisuje tytuł książki.
        self.author = author  # Zapisuje autora książki.
        self.pages = pages  # Zapisuje całkowitą liczbę stron.
        self.current_page = 1  # Ustawia domyślną bieżącą stronę na 1.
        self.is_open = False  # Określa stan książki (domyślnie zamknięta: False).
        self.price = price  # Zapisuje cenę książki.

    def open(self):  # Metoda otwierająca książkę.
        self.is_open = True  # Zmienia stan książki na otwartą (True).
    
    def close(self):  # Metoda zamykająca książkę.
        self.is_open = False  # Zmienia stan książki na zamkniętą (False).
    
    def change_page(self,page):  # Metoda ustawiająca aktualnie czytaną stronę.
        self.current_page = page  # Zapisuje nowy numer strony w atrybucie self.current_page.

    def display_info(self):  # Metoda wyświetlająca szczegóły o książce oraz status jej czytania.
        print(f"My favourite book is {self.title}.")  # Wyświetla tytuł książki.
        print(f"Written by {self.author}.")  # Wyświetla autora książki.
        print(f"This book has {self.pages} pages.")  # Wyświetla liczbę stron.
        print(f"Price: {self.price}.")  # Wyświetla cenę.
        if self.is_open:  # Sprawdza, czy książka jest aktualnie otwarta:
            print(f"I am just reading the book, page {self.current_page}.")  # Jeśli tak, podaje numer czytanej strony.
        else:  # W przeciwnym razie (gdy książka jest zamknięta):
            print("I am going to read the book later.")  # Informuje, że książka będzie czytana później.


def main():  # Główna funkcja testująca działanie klasy Book.
    favourite_book = Book(  # Tworzy obiekt ulubionej książki z podanymi parametrami.
        "Harry Potter and the Philosopher's Stone",
        "J. K. Rowling", 223,48)

    favourite_book.open()  # Otwiera książkę.
    favourite_book.change_page(15)  # Przechodzi na stronę 15.
    favourite_book.display_info()  # Wyświetla informacje o książce (pokaże stronę 15).
    favourite_book.close()  # Zamyka książkę.

if __name__ =="__main__":  # Uruchamia program główny.
    main()
