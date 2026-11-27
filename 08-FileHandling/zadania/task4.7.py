# Zadanie 4.7: zlicza liczbę samogłosek w tekście wpisanym przez użytkownika.

import re  # Importuje moduł 're' do obsługi wyrażeń regularnych.

text = input('Enter text: ')  # Pobiera dowolny tekst wpisany przez użytkownika z klawiatury.
vowels = re.findall(r'[aeiouAEIOU]', text)  # Wyszukuje w tekście wszystkie wystąpienia znaków z zestawu [aeiouAEIOU] i zwraca je jako listę.
print('Number of vowels:', len(vowels))  # Wyświetla liczbę znalezionych samogłosek (długość listy).
