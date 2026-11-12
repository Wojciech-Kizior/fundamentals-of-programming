# Zadanie 6.9: uproszczone rozpoznanie imienia zakończonego literą a.
# Stosujemy regułę z ćwiczenia; sama końcówka nie rozpoznaje poprawnie wszystkich imion.

name = input('Enter name: ').strip()  # Pobieramy imię od użytkownika za pomocą funkcji input() i od razu używamy metody .strip(), która usuwa ewentualne zbędne spacje z początku i końca wprowadzonego tekstu.
if name.lower().endswith('a'):  # Najpierw konwertujemy cały ciąg na małe litery za pomocą metody .lower() (dzięki czemu program zignoruje wielkość liter), a następnie sprawdzamy metodą .endswith('a'), czy imię kończy się literą 'a'.
    print(f'{name} -- Polish female name')  # Wyświetlamy sformatowany komunikat potwierdzający, że podane imię spełnia uproszczoną regułę rozpoznawania polskich imion żeńskich.