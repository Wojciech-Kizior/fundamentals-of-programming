# Zadanie 6.10: wiek psa przeliczony według uproszczenia z ćwiczenia.
# Przez pierwsze 2 lata dodajemy po 10.5 psiego roku, a za każdy kolejny rok po 4.

dog_age = float(input("Enter the dog's age in human years: "))  # Pobieramy od użytkownika wiek psa w ludzkich latach jako liczbę zmiennoprzecinkową (float), co pozwala na podanie wartości z częścią dziesiętną.
dog_years = None  # Inicjalizujemy zmienną dog_years wartością specjalną None (brak wartości), dopóki nie przeliczymy poprawnego wieku.
if dog_age < 0:  # Sprawdzamy za pomocą instrukcji warunkowej, czy podany wiek nie jest ujemny (co jest fizycznie niemożliwe).
    print('Incorrect age')  # Informujemy użytkownika o podaniu błędnej, ujemnej wartości wieku.
elif dog_age <= 2:  # Sprawdzamy, czy pies ma najwyżej dwa lata (pierwsze dwa lata życia).
    dog_years = dog_age * 10.5  # Mnożymy wiek psa przez wskaźnik 10.5 (zgodnie z regułą dla pierwszych dwóch lat).
else:  # Klauzula else obsługuje wszystkie przypadki, w których pies ma więcej niż dwa lata.
    dog_years = 2 * 10.5 + (dog_age - 2) * 4  # Liczymy wiek: stałe 21 lat za pierwsze dwa lata plus 4 psie lata za każdy kolejny rok powyżej dwójki.
if dog_years is not None:  # Warunek bezpieczeństwa: wyświetlamy wynik tylko wtedy, gdy wiek został poprawnie przeliczony (dane wejściowe były poprawne).
    print(f"The dog's age in dog's years is {dog_years:g} years.")  # Wyświetlamy ostateczny przeliczony wiek psa sformatowany za pomocą modyfikatora :g (dla 15 lat otrzymamy wynik 73).