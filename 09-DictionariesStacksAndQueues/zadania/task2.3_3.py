# Zadanie 2.3: usuwa zduplikowane adresy e-mail z listy, zamieniając ją na zbiór (set).

emails = ["john@example.com", "jane@example.com", "john@example.com", "alex@example.com"]  # Lista adresów e-mail zawierająca duplikat ("john@example.com").
unique_emails = set(emails)  # Konwertuje listę na zbiór (set), co automatycznie usuwa powtarzające się elementy.
print(unique_emails)  # Wyświetla zbiór unikalnych adresów e-mail.
