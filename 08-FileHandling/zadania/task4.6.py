# Zadanie 4.6: zlicza liczbę linii, znaków oraz słów w pliku podanym przez użytkownika z obsługą błędów.

try:  # Otwiera blok 'try', który chroni program przed błędem, jeśli podany plik nie istnieje.
    file_name = input('File name: ')  # Pyta użytkownika o nazwę pliku do przeanalizowania.
    with open(file_name, 'r') as file:  # Próbuje otworzyć wskazany plik w trybie do odczytu ('r').
        content = file.read()  # Wczytuje całą zawartość pliku jako tekst.

    lines = content.splitlines()  # Dzieli tekst na listę pojedynczych linii.
    words = content.split()  # Dzieli tekst po białych znakach (spacjach, enterach) na listę wszystkich słów.

    print('Number of lines:', len(lines))  # Liczy elementy na liście linii i wyświetla wynik.
    print('Number of characters:', len(content))  # Liczy wszystkie znaki w tekście (łącznie ze spacjami i enterami).
    print('Number of words:', len(words))  # Liczy elementy na liście słów i wyświetla wynik.
except FileNotFoundError:  # Przechwytuje konkretny błąd braku pliku o podanej nazwie.
    print(f'File {file_name} does not exist.')  # Wyświetla czytelny komunikat zamiast przerywać program błędem.
