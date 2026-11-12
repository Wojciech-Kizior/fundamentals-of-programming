# Zadanie 8.7: zapis liczby całkowitej w systemie dwójkowym i szesnastkowym.
# Przykład: 125 -> 0b1111101 w systemie dwójkowym oraz 0x7d w szesnastkowym.

number = int(input('Enter number: '))  # Wczytujemy liczbę całkowitą podaną przez użytkownika.
print(f'Binary number: {bin(number)}')  # Funkcja bin() konwertuje liczbę na system dwójkowy (dodając przedrostek 0b).
print(f'Hexadecimal number: {hex(number)}')  # Funkcja hex() konwertuje liczbę na system szesnastkowy (dodając przedrostek 0x).