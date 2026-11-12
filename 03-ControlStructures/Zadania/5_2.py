# Zadanie 5.2: wyświetlanie kolejnych liczb za pomocą pętli while.

count = 0  # Inicjalizujemy zmienną licznika (zmienną sterującą) wartością początkową 0.
while count < 5:  # Pętla while powtarza zagnieżdżony blok kodu tak długo, jak długo warunek (count < 5) pozostaje prawdziwy.
    print(count)  # Wyświetlamy bieżącą wartość zmiennej count w osobnym wierszu (kolejno pojawią się: 0, 1, 2, 3 i 4).
    count += 1  # Zwiększamy wartość licznika o 1 (skrót od: count = count + 1); jest to kluczowe, aby pętla mogła kiedyś osiągnąć fałszywy warunek i się zakończyć, zapobiegając pętli nieskończonej.