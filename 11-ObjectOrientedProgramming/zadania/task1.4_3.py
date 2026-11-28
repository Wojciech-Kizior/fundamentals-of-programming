# Zadanie 1.4: definiuje klasę SocialMediaProfile pozwalającą dodawać posty i wyświetlać oś czasu użytkownika.

class SocialMediaProfile:  # Definiuje klasę reprezentującą profil w mediach społecznościowych.
    def __init__(self, username):  # Konstruktor przyjmujący nazwę użytkownika.
        self.username = username  # Zapisuje nazwę użytkownika w atrybucie obiektu.
        self.posts = []  # Tworzy pustą listę na posty opublikowane przez użytkownika.

    def add_post(self, content):  # Metoda dodająca nowy wpis do profilu.
        self.posts.append(content)  # Dopisuje treść posta na koniec listy self.posts.
        print(f"{self.username} added a new post: {content}")  # Wyświetla potwierdzenie dodania wpisu.

    def display_timeline(self):  # Metoda wyświetlająca wszystkie posty na osi czasu użytkownika.
        count = 0  # Inicjuje licznik numerujący kolejne wpisy.
        print(self.username)  # Wyświetla nazwę właściciela profilu.
        for i in self.posts:  # Przechodzi kolejno przez wszystkie posty zapisane na liście.
            count += 1  # Zwiększa numer porządkowy posta o 1.
            print(f"{count},{i}")  # Wypisuje numer posta oraz jego treść.

if __name__ == "__main__":  # Blok uruchamiany przy bezpośrednim starcie programu.
    profile = SocialMediaProfile('johndoe')  # Tworzy profil dla użytkownika 'johndoe'.
    profile.add_post("Hello, world!")  # Dodaje pierwszy post.
    profile.add_post("Had a great day at the park!")  # Dodaje drugi post.
    profile.add_post("What's up, Natalie? How are you?")  # Dodaje trzeci post.
    profile.display_timeline()  # Wyświetla pełną oś czasu z wszystkimi trzema postami.
