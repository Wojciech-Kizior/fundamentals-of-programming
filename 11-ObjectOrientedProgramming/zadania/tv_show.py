# Moduł tv_show.py: importuje klasę TV z pliku tv.py i uruchamia symulację działania telewizora.

from tv import TV  # Importuje klasę TV z modułu 'tv.py'.

def main():  # Główna funkcja testująca wszystkie funkcje telewizora.
    my_tv = TV()  # Tworzy obiekt telewizora.
    my_tv.show_status()  # Sprawdza status (wyłączony).
    my_tv.turn_on()  # Włącza telewizor.
    my_tv.show_status()  # Sprawdza status (włączony, kanał 1, głośność 0).
    my_tv.show_channels()  # Wyświetla listę kanałów (jeszcze pusta).
    my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"])  # Programuje 6 kanałów.
    my_tv.show_channels()  # Wyświetla zaprogramowane kanały.
    my_tv.show_status()  # Wyświetla status (teraz z nazwą TVP1).

    my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery", "TVP Info"])  # Aktualizuje listę do 7 kanałów.
    my_tv.set_channel(4)  # Przełącza na kanał 4 (TVN).
    my_tv.show_status()
    my_tv.set_channel(7)  # Przełącza na kanał 7 (TVP Info).
    my_tv.show_status()
    my_tv.set_channel(10)  # Przełącza na kanał 10 (poza zakresem listy – wyświetli się bez nazwy).
    my_tv.show_status()

    for i in range(12):  # Próbuje podgłośnić 12 razy z rzędu, aby przetestować blokadę na poziomie 10.
        my_tv.volume_up()
    my_tv.show_status()  # Głośność zatrzyma się na 10.
    my_tv.volume_down()  # Ścisza o 1 (do 9).
    my_tv.show_status()

    my_tv.turn_off()  # Wyłącza telewizor.
    my_tv.show_status()

if __name__ == "__main__":  # Uruchamia program główny.
   main()
