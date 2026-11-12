# Zadanie 6.5: opis temperatury według progów z ćwiczenia.
# Przykłady: 33 -> hot; 30 -> warm; 8 i 0 -> cold; -2 -> frost.

temperature = float(input('Enter temperature in degrees Celsius: '))  # Wczytujemy wartość temperatury od użytkownika i konwertujemy wpisany tekst na liczbę zmiennoprzecinkową (float), dzięki czemu program poprawnie obsłuży wartości z kropką dziesiętną.
if temperature > 35:  # Sprawdzamy najwyższy próg – czy temperatura przekracza 35 stopni Celsjusza.
    print('It is extremely hot')  # Wyświetlamy informację o ekstremalnym upale dla wartości powyżej 35.
elif temperature > 30:  # Po odrzuceniu wyższego przedziału sprawdzamy kolejny warunek – czy temperatura jest większa niż 30 stopni (czyli mieści się w przedziale (30, 35]).
    print('It is hot')  # Wyświetlamy komunikat opisujący gorącą pogodę.
elif temperature >= 15:  # Sprawdzamy, czy temperatura wynosi co najmniej 15 stopni (aż do 30 włącznie).
    print('It is warm')  # Wyświetlamy opis dla ciepłej pogody.
elif temperature >= 0:  # Sprawdzamy przedział temperatur od 0 włącznie do mniej niż 15 stopni.
    print('It is cold')  # Wyświetlamy komunikat opisujący chłodną aurę.
else:  # Klauzula else obsługuje wszystkie pozostałe przypadki – czyli temperatury ściśle mniejsze od zera.
    print('Warning, frost')  # Wyświetlamy ostrzeżenie o mrozie.