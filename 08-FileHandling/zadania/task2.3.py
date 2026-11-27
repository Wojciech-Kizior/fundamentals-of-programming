# Zadanie 2.3: tworzy kopię pliku tekstowego.

original_file = 'healthy_lifestyle.txt'  # Nazwa pliku źródłowego, z którego kopiujemy dane.
target_file = 'copy_healthy_lifestyle.txt'  # Nazwa nowego pliku, w którym zapiszemy kopię.

with open(original_file, 'r') as file:  # Otwiera oryginalny plik w trybie do odczytu ('r').
    content = file.read()  # Wczytuje całą zawartość pliku naraz do zmiennej 'content'.

with open(target_file, 'w') as file:  # Otwiera (lub tworzy) plik docelowy w trybie do zapisu ('w').
    file.write(content)  # Zapisuje całą skopiowaną zawartość do nowego pliku.
