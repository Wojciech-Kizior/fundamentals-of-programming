# Zadanie 4.5: odczytuje treść wiadomości e-mail z pliku i wyciąga z niej poszczególne elementy za pomocą własnego modułu.

import emails  # Importuje zewnętrzny/własny plik modułu 'emails.py' zawierający funkcje do analizy e-maila.

with open('email.txt', 'r') as file:  # Otwiera plik email.txt w trybie do odczytu ('r').
    content = file.read()  # Wczytuje całą treść wiadomości jako jeden długi tekst.

print('Sender:', emails.email_sender(content))  # Wywołuje funkcję z modułu 'emails', aby znaleźć i wyświetlić nadawcę.
print('Recipient:', emails.email_recipient(content))  # Wywołuje funkcję wyciągającą odbiorcę wiadomości.
print('Subject:', emails.email_subject(content))  # Wywołuje funkcję wyciągającą temat wiadomości.
print('Body:')  # Wyświetla nagłówek sekcji z treścią wiadomości.
print(emails.email_body(content))  # Wywołuje funkcję wyciągającą właściwą treść (ciało) e-maila.
