# Zadanie 5.14: symulacja kolejki obsługi klienta z automatycznym nadawaniem numerków (FIFO).

import queue  # Importuje moduł 'queue' udostępniający klasyczną kolejkę FIFO.

customers = queue.Queue()  # Tworzy kolejkę FIFO (First In, First Out – kto pierwszy przyszedł, ten pierwszy obsłużony).
next_ticket = 1  # Inicjuje licznik numerków biletów od wartości 1.

while True:  # Główna pętla menu programu.
    print('1. New customer (take ticket)')  # Opcja 1: pobranie biletu przez nowego klienta.
    print('2. Serve next customer')  # Opcja 2: obsłużenie następnego klienta z kolejki.
    print('0. Quit')  # Opcja 0: zakończenie programu.
    choice = input('Select option: ')  # Pobiera wybór użytkownika z klawiatury.

    if choice == '1':  # Gdy wybrano opcję 1 (nowy klient):
        customers.put(next_ticket)  # Dodaje aktualny numerek klienta na koniec kolejki.
        print(f'Your ticket number: {next_ticket}')  # Wyświetla klientowi jego przydzielony numer.
        next_ticket += 1  # Zwiększa licznik o 1 dla kolejnej osoby.
    elif choice == '2':  # Gdy wybrano opcję 2 (obsługa klienta):
        if not customers.empty():  # Sprawdza, czy w kolejce czeka jakikolwiek klient.
            ticket = customers.get()  # Pobiera i usuwa z początku kolejki numer najdłużej czekającego klienta.
            print(f'Now serving ticket number: {ticket}')  # Wyświetla komunikat z numerem obsługiwanego biletu.
        else:  # Jeśli kolejka jest pusta:
            print('No customers waiting.')  # Informuje, że nie ma oczekujących klientów.
    elif choice == '0':  # Gdy wybrano opcję 0:
        break  # Przerywa pętlę i kończy działanie programu.
