# Zadanie 6.14: sprawdzenie, czy osoba ma co najmniej dwa z trzech kont.

facebook = True    # Dane: facebook = True
twitter = False    # Dane: twitter = False
instagram = True   # Dane: instagram = True

if (facebook and twitter) or (facebook and instagram) or (twitter and instagram):
    print('You are a good influencer!')  # Wynik: wypisuje komunikat (warunek spełniony)
else:
    print('You need at least two accounts.')