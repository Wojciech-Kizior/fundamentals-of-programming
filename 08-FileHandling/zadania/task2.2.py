# Zadanie 2.2: zapisuje Siedem Cudów Świata do pliku w kolejności alfabetycznej.

seven_wonders = [  # Tworzy listę zawierającą siedem nazw tekstowych.
    "Great Wall of China",
    "Petra",
    "Christ the Redeemer",
    "Machu Picchu",
    "Chichen Itza",
    "Roman Colosseum",
    "Taj Mahal"
]

file_name = 'seven_wonders.txt'  # Zapisuje nazwę pliku docelowego w zmiennej.

sorted_wonders = sorted(seven_wonders)  # Tworzy nową listę z elementami posortowanymi alfabetycznie (A-Z).

with open(file_name, 'w') as file:  # Otwiera plik do zapisu ('w') — jeśli plik nie istnieje, tworzy go; jeśli istnieje, nadpisuje.
    for item in sorted_wonders:  # Przechodzi po kolei przez każdy posortowany element listy.
        file.write(item + '\n')  # Zapisuje nazwę cudu świata do pliku i dopisuje znak nowej linii (\n), aby każdy był w osobnym wierszu.
