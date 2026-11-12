# Zadanie 6.7: numery Unicode kolejnych liter imienia.
name = "John"  # Zapisujemy przykładowe imię w zmiennej.
for letter in name:  # Pętla for przechodzi po kolei przez każdą literę w podanym tekście.
    print(f"The letter {letter} has a code {ord(letter)}")  # Wypisujemy aktualnie badaną literę oraz jej kod Unicode za pomocą funkcji ord().