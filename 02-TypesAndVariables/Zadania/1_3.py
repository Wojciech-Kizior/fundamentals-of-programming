# Przykładowe dane do sprawdzenia obliczeń: wzrost 170 cm, masa 65 kg; wynik: 22.49.

height = input("Podaj wzrost w cm: ")  # Pytamy użytkownika o wzrost i zapisujemy to jako tekst (string).
weight = input("Podaj masę w kg: ")  # Pytamy użytkownika o wagę i też zapisujemy jako tekst.
height = int(height)  # Zmieniamy tekst ze wzrostem na normalną liczbę (np. z "180" na 180).
weight = int(weight)  # Zmieniamy tekst z wagą na normalną liczbę (np. z "75" na 75).
bmi = weight / (height / 100) ** 2  # Dzielimy wagę przez wzrost w metrach podniesiony do kwadratu (wzór na BMI).
bmi = round(bmi, 2)  # Zaokrąglamy wynik BMI do dwóch miejsc po przecinku, żeby ładnie wyglądał.
print("Twoje BMI:", bmi)  # Wyświetlamy gotowy wynik na ekranie.