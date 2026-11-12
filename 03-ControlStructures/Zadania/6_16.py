# Zadanie 6.16: czas prania z opcjonalnym płukaniem i wirowaniem.

program = input('Select washing program: (j)acket, (u)nderwear, (s)hoes: ').strip().lower()
extra_rinse = input('Extra rinse? (y/n): ').strip().lower() == 'y'
extra_spin = input('Extra spin? (y/n): ').strip().lower() == 'y'

total_washing_time = 0

if program == 'j':
    total_washing_time = 40  # Dane: program j (kurtka) | Wynik: 40 minut
elif program == 'u':
    total_washing_time = 70  # Dane: program u (bielizna) | Wynik: 70 minut
elif program == 's':
    total_washing_time = 20  # Dane: program s (buty) | Wynik: 20 minut

if program in ('j', 'u', 's'):
    if extra_rinse:
        total_washing_time += 15  # Dane: dodatkowe płukanie (+15 min)
    if extra_spin:
        total_washing_time += 9   # Dane: dodatkowe wirowanie (+9 min)
    print(f'Total washing time: {total_washing_time} minutes')  # Wynik: łączny czas
else:
    print('Incorrect washing program')  # Wynik: błąd programu