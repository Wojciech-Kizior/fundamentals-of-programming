# Zadanie 2.4: znajduje nieobecnych studentów za pomocą różnicy zbiorów (operator '-').

all_students = {"Alice", "John", "Sara", "Bob"}  # Zbiór wszystkich zapisanych studentów.
attended_students = {"Alice", "Bob"}  # Zbiór studentów obecnych na zajęciach.

absent_students = all_students - attended_students  # Oblicza różnicę zbiorów: elementy z 'all_students', których nie ma w 'attended_students'.
print(absent_students)  # Wyświetla zbiór nieobecnych studentów ({"John", "Sara"}).
