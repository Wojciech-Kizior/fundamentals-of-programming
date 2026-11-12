# Zadanie 8.3: zamiana stopni Celsjusza na kelwiny i stopnie Fahrenheita.

celsius = float(input('Enter temperature in degrees Celsius: '))  # Wczytujemy temperaturę w stopniach Celsjusza jako liczbę zmiennoprzecinkową.
kelvin = celsius + 273.15  # Dodajemy 273.15, aby przeliczyć temperaturę na skale Kelwina.
fahrenheit = celsius * 9 / 5 + 32  # Przeliczamy stopnie Celsjusza na Fahrenheity według standardowego wzoru matematycznego.
print(f'Temperature in Kelvin: {kelvin:.2f} K')  # Wyświetlamy wynik w kelwinach, zaokrąglony do dwóch miejsc po kropce dziesiętnej.
print(f'Temperature in Fahrenheit: {fahrenheit:.2f} F')  # Wyświetlamy wynik w stopniach Fahrenheita, również z dwiema cyframi po kropce.