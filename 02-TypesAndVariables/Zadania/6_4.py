# Zadanie 6.4: odczytanie danych pracownika za pomocą wycinków tekstu.
# W zapisie [początek:koniec] początek należy do wycinka, a koniec już nie; pozycje liczymy od 0.
employee = "Mr. John May, born on 1998-02-16"  # Zapisujemy cały tekst z danymi pracownika w zmiennej.
print(f"Name: {employee[4:8]}")  # Wycinek [4:8] bierze znaki od indeksu 4 do 7, czyli imię (John).
print(f"Surname: {employee[9:12]}")  # Wycinek [9:12] bierze znaki od 9 do 11, czyli nazwisko (May).
print(f"Born: {employee[22:32]}")  # Wycinek [22:32] bierze znaki od 22 do 31, czyli datę (1998-02-16).
print(f"Initials: {employee[4]}{employee[9]}")  # Łączymy pojedyncze litery z konkretnych pozycji, otrzymując inicjały (JM).