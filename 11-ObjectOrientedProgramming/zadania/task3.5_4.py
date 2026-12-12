# Zadanie 3.5: definiuje klasę TV symulującą działanie telewizora (włączanie, kanały, głośność, status).

class TV:  # Definiuje klasę TV reprezentującą odbiornik telewizyjny.
    def __init__(self):  # Konstruktor ustawiający domyślny stan nowego telewizora.
        self.is_on = False  # Telewizor jest domyślnie wyłączony.
        self.channel_no = 1  # Domyślnie ustawiony kanał nr 1.
        self.channels = []  # Pusta lista dostępnych kanałów.
        self.volume = 0  # Domyślna głośność ustawiona na 0.

    def turn_off(self):  # Metoda wyłączająca telewizor.
        self.is_on = False

    def turn_on(self):  # Metoda włączająca telewizor.
        self.is_on = True 

    def set_channel(self,new_channel_no):  # Metoda zmieniająca numer aktywnego kanału.
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):  # Metoda zapisująca listę dostępnych kanałów w telewizorze.
        self.channels = channels_list

    def volume_up(self):  # Metoda zwiększająca głośność o 1 (maksymalnie do 10).
        if self.volume < 10:  # Sprawdza, czy nie osiągnięto maksymalnej głośności 10.
            self.volume += 1  # Zwiększa głośność o 1.

    def volume_down(self):  # Metoda zmniejszająca głośność o 1 (minimalnie do 0).
        if self.volume > 0:  # Sprawdza, czy głośność jest większa od 0.
            self.volume -= 1  # Zmniejsza głośność o 1.

    def show_channels(self):  # Metoda wyświetlająca ponumerowaną listę zapisanych kanałów.
        print('Channel list:')  # Nagłówek listy kanałów.
        count = 0  # Licznik numerujący kanały.
        for channel in self.channels:  # Przechodzi kolejno przez nazwy kanałów na liście.
            count += 1  # Zwiększa numer kanału o 1.
            print(f"{count}. {channel}")  # Wyświetla numer i nazwę kanału.

    def show_status(self):  # Metoda wyświetlająca aktualny stan telewizora.
        if self.is_on:  # Jeśli telewizor jest włączony:
            if self.channel_no <= len(self.channels):  # Sprawdza, czy wybrany numer kanału mieści się na liście kanałów.
                name = self.channels[self.channel_no - 1]  # Pobiera nazwę kanału (indeksowanie od 0, więc channel_no - 1).
                print(f"TV is on, channel {self.channel_no} ({name}), volume {self.volume}")  # Wyświetla status z nazwą kanału i głośnością.
            else:  # Jeśli numer kanału wykracza poza listę zapisanych stacji:
                print(f"TV is on, channel {self.channel_no}, volume {self.volume}")  # Wyświetla sam numer kanału bez nazwy.
        else:  # Jeśli telewizor jest wyłączony:
            print("TV is off")  # Informuje, że telewizor jest wyłączony.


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
