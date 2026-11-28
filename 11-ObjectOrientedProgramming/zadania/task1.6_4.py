# Zadanie 1.6: definiuje klasę Phone zarządzającą stanem włączenia, poziomem baterii oraz głośnością telefonu.

class Phone:  # Definiuje klasę Phone reprezentującą telefon komórkowy.
    def __init__(self,battery_level,is_on,volume):  # Konstruktor przyjmujący początkowy stan baterii, włączenia i głośności.
        self.battery_level = battery_level  # Zapisuje poziom naładowania baterii (%).
        self.is_on = is_on  # Zapisuje informację, czy telefon jest włączony (True/False).
        self.volume = volume  # Zapisuje aktualny poziom głośności.

    def turn_on(self):  # Metoda włączająca telefon.
        self.is_on = True  # Ustawia flagę włączenia na True.

    def charge(self, amount):  # Metoda ładująca baterię o podaną wartość.
        self.battery_level += amount  # Zwiększa aktualny poziom baterii o wartość 'amount'.

    def set_volume(self):  # Metoda zwiększająca głośność o wartość wpisaną przez użytkownika.
        level = int(input("Enter a volume level: "))  # Pobiera z klawiatury liczbę całkowitą określającą zmianę głośności.
        self.volume += level  # Dodaje wpisaną wartość do aktualnej głośności telefonu.


def main():  # Główna funkcja programu.
    phone = Phone(  # Tworzy obiekt telefonu (bateria 45%, włączony, głośność 20).
        45,True,20
    )
    phone.turn_on()  # Wywołuje metodę włączającą telefon.
    phone.charge(27)  # Ładuje baterię o 27% (45 + 27 = 72%).
    phone.set_volume()  # Pyta użytkownika o poziom głośności i aktualizuje ją.
    print(f'Phone is on: {phone.is_on}, Battery: {phone.battery_level}, Volume: {phone.volume}')  # Wypisuje aktualny stan telefonu.
    
if __name__ =="__main__":  # Uruchamia funkcję main() przy starcie skryptu.
    main()
