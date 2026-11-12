# Zadanie 5.3: pobieranie imienia aż do podania niepustego tekstu.

name = ""  # Inicjalizujemy zmienną name pustym łańcuchem znaków, aby warunek pętli while na starcie był spełniony (True).
while name == "":  # Pętla while ponawia pytania tak długo, jak długo zmienna name nie zawiera żadnych znaków.
    name = input("Enter your name: ").strip()  # Wczytujemy wpisany tekst od użytkownika i od razu usuwamy ewentualne spacje brzegowe za pomocą metody strip() (dzięki temu wpisanie samych spacji również nie zostanie uznane za poprawne imię).
print(f"Hello {name}")  # Wyświetlamy powitanie z podanym imieniem po zakończeniu pętli.