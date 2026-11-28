# Zadanie 1.1: definiuje klasę Student, tworzy trzy obiekty studentów i wyświetla ich dane.

class Student():  # Definiuje klasę (szablon) Student reprezentującą pojedynczego studenta.
    def __init__(self):  # Konstruktor uruchamiany automatycznie podczas tworzenia nowego obiektu klasy Student.
        self.name = ""  # Inicjuje atrybut 'name' (imię) pustym tekstem.
        self.age = 0  # Inicjuje atrybut 'age' (wiek) wartością 0.
        self.major = ""  # Inicjuje atrybut 'major' (kierunek studiów) pustym tekstem.

def main():  # Definiuje główną funkcję programu.
    student1 = Student()  # Tworzy pierwszy obiekt (instancję) klasy Student.
    student2 = Student()  # Tworzy drugi obiekt klasy Student.
    student3 = Student()  # Tworzy trzeci obiekt klasy Student.
    student1.name = "Dominic"  # Przypisuje imię pierwszemu studentowi.
    student1.age = 19  # Przypisuje wiek pierwszemu studentowi.
    student1.major = "Computer Science"  # Przypisuje kierunek studiów pierwszemu studentowi.
    student2.name = "Olivia"  # Przypisuje imię drugiemu studentowi.
    student2.age = 21  # Przypisuje wiek drugiemu studentowi.
    student2.major = "Economics"  # Przypisuje kierunek studiów drugiemu studentowi.
    student3.name = "Patric"  # Przypisuje imię trzeciemu studentowi.
    student3.age = 23  # Przypisuje wiek trzeciemu studentowi.
    student3.major = "Economics"  # Przypisuje kierunek studiów trzeciemu studentowi.
    
    print('LIST OF STUDENTS')  # Wyświetla nagłówek listy studentów.
    print('================')  # Wyświetla linię oddzielającą pod nagłówkiem.
    print(f'{student1.name}, {student1.age} years old, {student1.major}')  # Wypisuje sformatowane dane pierwszego studenta.
    print(f'{student2.name}, {student2.age} years old, {student2.major}')  # Wypisuje sformatowane dane drugiego studenta.
    print(f'{student3.name}, {student3.age} years old, {student3.major}')  # Wypisuje sformatowane dane trzeciego studenta.

if __name__ == "__main__":  # Sprawdza, czy skrypt został uruchomiony bezpośrednio (a nie zaimportowany jako moduł).
    main()  # Wywołuje główną funkcję programu.
