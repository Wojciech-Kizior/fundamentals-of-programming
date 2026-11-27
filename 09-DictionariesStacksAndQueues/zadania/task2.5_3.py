# Zadanie 2.5: wyszukuje wiadomości spamowe za pomocą części wspólnej zbiorów (operator '&').

emails_received = {"john@example.com", "spam1@example.com", "spam2@example.com", "jane@example.com"}  # Zbiór odebranych wiadomości e-mail.
spam_list = {"spam1@example.com", "spam2@example.com"}  # Zbiór znanych adresów spamowych.

spam_emails = emails_received & spam_list  # Wyznacza część wspólną (przecięcie) obu zbiorów: adresy, które występują jednocześnie tu i tu.
print("Spam emails:", spam_emails)  # Wyświetla znalezione adresy spamowe.
