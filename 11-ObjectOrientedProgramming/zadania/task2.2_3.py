# Zadanie 2.2: definiuje klasę Song z metodą specjalną __str__ do czytelnego wyświetlania danych utworu.

class Song:  # Definiuje klasę Song reprezentującą utwór muzyczny.
   def __init__(self,artist, title, album, year):  # Konstruktor przyjmujący wykonawcę, tytuł, album i rok wydania.
      self.artist = artist  # Zapisuje wykonawcę utworu.
      self.title = title  # Zapisuje tytuł utworu.
      self.album = album  # Zapisuje nazwę albumu.
      self.year = year  # Zapisuje rok wydania.
      
   def __str__(self):  # Metoda specjalna definiująca tekstową reprezentację obiektu (wywoływana np. przez print()).
      return f"Performer: {self.artist}\nTitle:     {self.title}\nAlbum:     {self.album}\nYear:      {self.year}"  # Zwraca sformatowany wieloliniowy opis utworu.

song1 = Song("Ed Sheeran", "Hearts Don't Break Around Here", "Divide", 2017)  # Tworzy obiekt pierwszego utworu.
song2 = Song("Queen", "Bohemian Rhapsody", "A Night at the Opera", 1975)  # Tworzy obiekt drugiego utworu.

print(song1)  # Wyświetla pierwszy utwór, automatycznie korzystając z metody __str__.
print()  # Wypisuje pustą linię oddzielającą oba utwory.
print(song2)  # Wyświetla drugi utwór, automatycznie korzystając z metody __str__.
