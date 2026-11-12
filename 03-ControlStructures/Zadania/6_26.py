# Zadanie 6.26: maksymalnie trzy próby wpisania PIN-u 0805.

correct_pin = '0805'  # Dane: poprawny PIN
pin_ok = False

for attempt in range(3):  # Pętla na maksymalnie 3 próby
    entered_pin = input('Enter the PIN code: ')  # Dane: wpisany PIN
    if entered_pin == correct_pin:
        pin_ok = True
        print('PIN is correct')  # Wynik: poprawny PIN
        break
    else:
        print('Incorrect...')  # Wynik: błędny PIN

if not pin_ok:
    print('Sorry, your payment card has been blocked.')  # Wynik: blokada karty po 3 próbach