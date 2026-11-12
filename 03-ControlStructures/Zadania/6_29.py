# Zadanie 6.29: wypisanie N pierwszych liczb pierwszych.

n = int(input('How many prime numbers should be printed? '))  # Dane: wczytuje liczbę n jako liczbę całkowitą

if n < 1:  # Warunek sprawdzający, czy n jest mniejsze od 1
    print('Enter a positive number of primes.')  # Wynik: komunikat o błędzie, gdy n jest mniejsze niż 1
else:  # Blok wykonujący się, gdy n jest prawidłowe (większe lub równe 1)
    found = 0  # Dane/Zmienna: licznik znalezionych już liczb pierwszych, startuje od 0
    candidate = 2  # Dane/Zmienna: pierwsza testowana liczba, od której zaczynamy szukanie (2 to najmniejsza liczba pierwsza)
    print('Prime numbers:', end=' ')  # Wynik: wypisuje nagłówek bez przechodzenia do nowej linii
    
    while found < n:  # Pętla wykonująca się dopóki nie znajdziemy dokładnie n liczb pierwszych
        is_prime = True  # Zmienna pomocnicza zakładająca, że badana liczba jest pierwsza
        divisor = 2  # Dane/Zmienna: pierwszy potencjalny dzielnik, od którego zaczynamy sprawdzanie
        
        while divisor * divisor <= candidate:  # Pętla sprawdzająca dzielniki do pierwiastka z badanej liczby
            if candidate % divisor == 0:  # Warunek: sprawdza czy liczba dzieli się bez reszty przez dany dzielnik
                is_prime = False  # Wynik: jeśli dzielnik pasuje, to liczba NIE jest pierwsza
                break  # Przerywa wewnętrzną pętlę sprawdzania dzielników
            divisor += 1  # Zwiększa dzielnik o 1, aby sprawdzić kolejną liczbę
            
        if is_prime:  # Warunek sprawdzający, czy pętla nie odnalazła żadnych dzielników
            print(candidate, end=' ')  # Wynik: wypisuje znalezioną liczbę pierwszą ze spacją
            found += 1  # Zwiększa licznik znalezionych liczb pierwszych o 1
            
        candidate += 1  # Przechodzi do sprawdzenia kolejnej liczby całkowitej
    print()  # Wynik: przechodzi do nowej linii po zakończeniu całego wypisywania