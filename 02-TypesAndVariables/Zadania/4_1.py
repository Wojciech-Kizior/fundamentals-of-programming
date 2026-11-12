# Zadanie 4.1: wyświetlanie danych za pomocą f-stringów.
# Dane Adama są przykładowe; możesz zmienić je na własne.
name = "Adam"  # Zapisujemy imię w zmiennej (tekst).
age = 20  # Zapisujemy wiek w zmiennej (liczba).
height = 180  # Zapisujemy wzrost w zmiennej (liczba).
print(f"My name is {name}.")  # Używamy f-stringa (litery f na początku), żeby wstawić zmienną {name} do tekstu.
print(f"I am {age} years old, and my height is {height} cm.")  # Wstawiamy wiek i wzrost w jedno zdanie za pomocą klamer.
print(f"In 6 years I will be {age + 6} years old.")  # Możemy też od razu wykonać dodawanie wewnątrz klamer ({age + 6}).