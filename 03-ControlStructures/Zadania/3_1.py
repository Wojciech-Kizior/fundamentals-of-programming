# Zadanie 3.1: przykłady operatorów logicznych and, or i not.

has_ticket = True  # Przypisujemy zmiennej logicznej informację, że przykładowa osoba posiada bilet (True).
has_id = False  # Przypisujemy zmiennej logicznej informację, że osoba nie posiada dokumentu tożsamości (False).
print(has_ticket and has_id)  # Operator 'and' zwraca True tylko wtedy, gdy oba wyrażenia są prawdziwe; ponieważ drugie to False, otrzymujemy wynik False.
print(has_ticket or has_id)  # Operator 'or' zwraca True, jeśli co najmniej jeden z operandów ma wartość True; ponieważ bilet to True, wynikiem jest True.
print(not has_ticket)  # Operator 'not' neguje (odwraca) wartość logiczną; ponieważ has_ticket to True, wynikiem negacji jest False.