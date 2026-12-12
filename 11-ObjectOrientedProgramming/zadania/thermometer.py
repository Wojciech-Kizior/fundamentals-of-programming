# Moduł thermometer.py: definiuje klasę Thermometer symulującą działanie termometru elektronicznego.

import random  # Importuje moduł 'random' służący do losowania wartości temperatury.

class Thermometer:  # Definiuje klasę Thermometer modelującą termometr lekarski.
    def __init__(self):  # Konstruktor ustawiający stan początkowy nowego termometru.
        self.is_on = False  # Termometr jest domyślnie wyłączony.
        self.temperature = 0  # Początkowy odczyt temperatury wynosi 0.

    def turn_on(self):  # Metoda włączająca termometr.
        self.is_on = True  # Zmienia stan urządzenia na włączony (True).

    def turn_off(self):  # Metoda wyłączająca termometr.
        self.is_on = False  # Zmienia stan urządzenia na wyłączony (False).

    def measure(self):  # Metoda wykonująca pomiar temperatury.
        self.temperature = round(random.uniform(34.0, 42.0), 1)  # Losuje temperaturę z zakresu 34.0–42.0°C i zaokrągla ją do 1 miejsca po przecinku.

    def show_temperature(self):  # Metoda wyświetlająca zmierzoną temperaturę wraz z diagnozą.
        message = f'Temperature: {self.temperature}C'  # Tworzy podstawowy komunikat z wartością temperatury.
        if self.temperature >= 41.0:  # Sprawdza, czy temperatura osiągnęła poziom krytyczny (>= 41.0°C):
            message += ' (CRITICAL TEMPERATURE!!)'  # Dopisuje ostrzeżenie o temperaturze krytycznej.
        elif self.temperature >= 37:  # W przeciwnym razie sprawdza, czy występuje gorączka (>= 37.0°C):
            message += ' (fever)'  # Dopisuje informację o gorączce.
        print(message)  # Wyświetla pełny komunikat na ekranie.
