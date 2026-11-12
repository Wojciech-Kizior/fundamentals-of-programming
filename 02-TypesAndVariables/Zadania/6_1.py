# Zadanie 6.1: liczba znaków w imieniu, nazwisku i pełnym imieniu z nazwiskiem.
# Anna May to dane przykładowe; możesz wpisać własne.
name = "Anna"  # Zapisujemy przykładowe imię w zmiennej (tekst).
surname = "May"  # Zapisujemy przykładowe nazwisko w zmiennej (tekst).
characters_in_name = len(name)  # Używamy funkcji len(), żeby policzyć litery w imieniu (4).
full_name = name + " " + surname  # Łączymy imię, spację oraz nazwisko w jeden cały tekst.
print(f"Your name has {characters_in_name} characters")  # Wyświetlamy liczbę znaków w samym imieniu.
print(f"Your surname has {len(surname)} characters")  # Liczymy i wyświetlamy znaki w nazwisku za pomocą len() w środku f-stringa (3).
print(f"Your full name has {len(full_name)} characters")  # Liczymy znaki w całości – len() policzy też dodaną spację (Anna May ma 8 znaków).