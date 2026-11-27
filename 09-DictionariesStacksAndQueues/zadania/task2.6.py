# Zadanie 2.6: łączy dwie listy kontaktów i usuwa duplikaty za pomocą sumy zbiorów (operator '|').

contacts_A = {"john@example.com", "alice@example.com", "bob@example.com"}  # Pierwszy zbiór kontaktów.
contacts_B = {"bob@example.com", "michael@example.com", "sara@example.com"}  # Drugi zbiór kontaktów.

merged_contacts = contacts_A | contacts_B  # Oblicza sumę zbiorów (union): łączy wszystkie elementy z obu zbiorów bez duplikatów.
print("Merged contacts:", merged_contacts)  # Wyświetla połączony zbiór kontaktów.

# Operatory na zbiorach (set):
# |  = suma (union) - wszystko z obu zbiorow, bez duplikatow
# &  = czesc wspolna (intersection) - co jest w OBU zbiorach naraz
# -  = roznica (difference) - co jest w pierwszym, a nie ma w drugim
# ^  = roznica symetryczna - co jest w jednym LUB drugim, ale NIE w obu naraz
# setow NIE mozna laczyc operatorem + (TypeError)
