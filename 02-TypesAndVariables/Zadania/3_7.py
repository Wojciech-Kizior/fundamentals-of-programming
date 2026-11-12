# Zadanie 3.7: podział ludności między półkulami według danych z zadania dla 2022 roku.

total = 8000000000  # Zapisujemy całą ludność świata (8 miliardów).
north = 7200000000  # Zapisujemy ile osób żyje na półkuli północnej.
south = total - north  # Odejmujemy północ od całości, żeby wyszło ilu ludzi jest na południu.
print("Ludność świata:", total)  # Pokazujemy na ekranie całkowitą liczbę ludzi.
print("Półkula północna:", north)  # Pokazujemy liczbę ludzi na północy.
print("Półkula północna w %:", north / total * 100)  # Dzielimy północ przez całość i mnożymy przez 100, żeby wyszedł procent.
print("Półkula południowa:", south)  # Pokazujemy liczbę ludzi na południu.
print("Półkula południowa w %:", south / total * 100)  # Liczymy procent dla ludności z południa.