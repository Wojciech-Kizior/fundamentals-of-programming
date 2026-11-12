# Zadanie 7.7: pięć losowań liczby całkowitej z przedziału od 5 do 10.
# Pętla powtarza losowanie pięć razy, aby od razu wykonać polecenie z ćwiczenia.

import random  # Importujemy moduł random, który udostępnia funkcje do generowania liczb losowych.
for i in range(5):  # Pętla for wykonuje się dokładnie 5 razy (dla i od 0 do 4).
    random_number = random.randint(5, 10)  # Losujemy liczbę całkowitą z domkniętego przedziału od 5 do 10 włącznie z oboma końcami.
    print(random_number)  # Wyświetlamy każdą wylosowaną liczbę w osobnym wierszu.