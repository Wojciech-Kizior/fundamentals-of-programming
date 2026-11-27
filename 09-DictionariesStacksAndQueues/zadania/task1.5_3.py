# Zadanie 1.5: przechowuje listę słowników z nazwami krajów i liczbą ludności oraz wypisuje je w wyrównanej tabeli.

countries = [  # Tworzy listę (tablicę), której każdy element jest osobnym słownikiem opisującym kraj.
    {"name":"Poland", "population":38000000},  # Słownik dla Polski.
    {"name":"Germany", "population":83000000},  # Słownik dla Niemiec.
    {"name":"France", "population":68000000},  # Słownik dla Francji.
    {"name":"Spain", "population":47000000},  # Słownik dla Hiszpanii.
    {"name":"Italy", "population":59000000}  # Słownik dla Włoch.
]

print(f"{'COUNTRY':<10}{'POPULATION':>12}")  # Drukuje nagłówek kolumn: 'COUNTRY' wyrównane do lewej (10 znaków), 'POPULATION' do prawej (12 znaków).
for country in countries:  # Przechodzi kolejno przez każdy słownik z listy 'countries'.
    print(f"{country['name']:<10}{country['population']:>12}")  # Wypisuje nazwę kraju (do lewej) oraz populację (do prawej) w równych kolumnach.
