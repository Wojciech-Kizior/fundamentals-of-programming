# Zadanie 8.4: zamiana wzrostu w centymetrach na stopy i cale.
# Wartość 170 cm pochodzi z przykładowego kodu; możesz zmienić ją na swój wzrost.
# Jedna stopa ma 12 cali, a jeden cal ma 2.54 cm.

cm = 170  # Zapisujemy przykładowy wzrost w centymetrach.
total_inches = cm / 2.54  # Przeliczamy całkowity wzrost z centymetrów na cale, dzieląc przez 2.54.
feet = int(total_inches // 12)  # Dzielimy całkowicie przez 12 za pomocą operatora //, aby uzyskać liczbę pełnych stóp.
inches = total_inches % 12  # Obliczamy pozostałe cale jako resztę z dzielenia przez 12 za pomocą operatora modulo (%).
print(f'I am {cm}cm tall, i.e. {feet} feet and {inches:.2f} inches')  # Wyświetlamy wynik, zaokrąglając cale do dwóch miejsc po kropce.