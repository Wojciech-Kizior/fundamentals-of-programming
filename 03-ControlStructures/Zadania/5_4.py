# Zadanie 5.4: odgadywanie wylosowanej liczby od 1 do 100.

import random  # Importujemy wbudowany moduł random, który udostępnia funkcje do generowania liczb losowych.
number_to_guess = random.randint(1, 100)  # Losujemy i zapisujemy tajemną liczbę całkowitą z przedziału zamkniętego od 1 do 100 włącznie.
user_guess = 0  # Inicjalizujemy zmienną user_guess wartością spoza zakresu losowania (np. 0), aby zagwarantować wejście do pętli while przy pierwszym sprawdzeniu warunku.
print("Guess the number between 1 and 100!")  # Wyświetlamy powitanie oraz informację o celu gry i zakresie liczb.
while user_guess != number_to_guess:  # Pętla while działa tak długo, aż wpisana przez użytkownika liczba nie będzie idealnie równa wylosowanej wartości.
    user_guess = int(input("Enter your guess: "))  # Wczytujemy kolejną próbę użytkownika z klawiatury i konwertujemy wpisany tekst na liczbę całkowitą (int).
    if user_guess < number_to_guess:  # Sprawdzamy za pomocą instrukcji warunkowej, czy podana liczba jest mniejsza od szukanej.
        print("Too low! Try again.")  # Wyświetlamy podpowiedź sugerującą podanie większej liczby w kolejnym kroku.
    elif user_guess > number_to_guess:  # Sprawdzamy, czy podana liczba jest większa od szukanej.
        print("Too high! Try again.")  # Wyświetlamy podpowiedź sugerującą podanie mniejszej liczby.
    else:  # Klauzula else obsługuje jedyny pozostały przypadek, czyli sytuację, gdy user_guess == number_to_guess.
        print("Congratulations! You guessed the correct number.")  # Informujemy użytkownika o trafieniu; po zakończeniu tej iteracji warunek pętli stanie się fałszywy i pętla się zakończy.