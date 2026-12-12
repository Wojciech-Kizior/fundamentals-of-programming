# Zadanie 4.5: tworzy obiekt termometru, włącza go, wykonuje pomiar temperatury, wyświetla wynik i wyłącza urządzenie.

from thermometer import Thermometer  # Importuje klasę Thermometer z pliku modułu 'thermometer.py'.

t = Thermometer()  # Tworzy obiekt termometru cyfrowego.
t.turn_on()  # Włącza termometr, aby umożliwić wykonanie pomiaru.
t.measure()  # Wykonuje pomiar temperatury ciała.
t.show_temperature()  # Wyświetla zmierzoną temperaturę wraz z odpowiednim komunikatem (np. gorączka / stan podgorączkowy).
t.turn_off()  # Wyłącza termometr po zakończeniu pomiaru.
