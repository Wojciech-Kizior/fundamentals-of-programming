# Zadanie 6.5: numer telefonu w trzech grupach po trzy cyfry.
# Wpisz dokładnie 9 cyfr bez spacji i kresek, np. 543097329.
phone = input("Enter phone number: ")  # Pytamy o numer telefonu i zapisujemy go jako tekst, żeby nie zgubić zer na początku.
formatted_phone = phone[0:3] + "-" + phone[3:6] + "-" + phone[6:9]  # Dzielimy tekst na trzy kawałki po trzy cyfry za pomocą wycinków i łączymy je myślnikami.
print(f"Phone number: {formatted_phone}")  # Wyświetlamy sfinalizowany, sformatowany numer telefonu.