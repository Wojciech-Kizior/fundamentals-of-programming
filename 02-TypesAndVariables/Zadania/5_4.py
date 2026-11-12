# Zadanie 5.4: obliczenie 23% podanej kwoty, zgodnie z przykładem w zadaniu.
# Kwotę dziesiętną wpisuj z kropką, np. 15.84.
amount = float(input("Enter amount: "))  # Pytamy użytkownika o kwotę i zamieniamy tekst na liczbę.
vat = amount * 0.23  # Mnożymy kwotę przez 0.23, żeby obliczyć 23% podatku VAT.
print(f"Amount  : {amount:6.2f}")  # Wyświetlamy kwotę sformatowaną na 6 miejsc szerokości, z 2 miejscami po przecinku.
print(f"VAT 23% : {vat:6.2f}")  # Wyświetlamy wyliczony VAT w takim samym formacie.