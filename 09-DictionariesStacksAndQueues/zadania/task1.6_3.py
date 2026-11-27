# Zadanie 1.6: wypisuje wpisy z książki telefonicznej dla imion zaczynających się na literę 'D'.

phone_book = {  # Tworzy słownik 'phone_book' mapujący imię (klucz) na numer telefonu (wartość).
    'John': '555-1234',
    'David': '555-5678',
    'Bob': '555-8765',
    'Charlie': '555-4321',
    'Diana': '555-9876',
    'Eve': '555-6543',
    'Frank': '555-3456',
    'Grace': '555-7890',
    'Hank': '555-1111',
    'Ivy': '555-2222',
    'Jack': '555-3333',
    'Daniel': '555-4444',
    'Liam': '555-5555',
    'Mia': '555-6666',
    'Nina': '555-7777',
    'Oscar': '555-8888',
    'Paul': '555-9999',
    'Dominic': '555-1010',
    'Rachel': '555-2020',
    'Sam': '555-3030'
}

for name, number in phone_book.items():  # Iteruje po wszystkich parach (imię, numer) w książce telefonicznej.
    if name[0] == 'D':  # Sprawdza, czy pierwszy znak imienia (indeks 0) to wielka litera 'D'.
        print(f'{name}: {number}')  # Wyświetla imię i przypisany numer telefonu, jeśli warunek jest spełniony.
