# Zadanie 3.1: analiza siedmiu zmiennych, ich wartości i typów.

company = "ABC Data"  # Tworzy zmienną 'company' z nazwą firmy jako tekst (str).
phone = "555-123-009"  # Tworzy zmienną 'phone' z numerem telefonu jako tekst (str).
employees = 25  # Tworzy zmienną 'employees' z liczbą pracowników (int).
remote_work = True  # Tworzy zmienną logiczną (bool) oznaczającą pracę zdalną.
big_company = employees > 100  # Sprawdza, czy liczba pracowników jest większa niż 100; daje False (bool).
income = 4500000  # Tworzy zmienną 'income' z kwotą dochodu (int).
income_per_person = income / employees  # Dzieli dochód przez liczbę pracowników; wynik to liczba z kropką (float).

print("Liczba zmiennych w analizowanym programie: 7")  # Wyświetla informację o liczbie zmiennych.
print("company:", company, "| typ:", type(company))  # Wyświetla wartość i typ zmiennej company.
print("phone:", phone, "| typ:", type(phone))  # Wyświetla wartość i typ zmiennej phone.
print("employees:", employees, "| typ:", type(employees))  # Wyświetla wartość i typ zmiennej employees.
print("remote_work:", remote_work, "| typ:", type(remote_work))  # Wyświetla wartość i typ zmiennej remote_work.
print("big_company:", big_company, "| typ:", type(big_company))  # Wyświetla wartość i typ zmiennej big_company.
print("income:", income, "| typ:", type(income))  # Wyświetla wartość i typ zmiennej income.
print("income_per_person:", income_per_person, "| typ:", type(income_per_person))  # Wyświetla wynik dzielenia i jego typ.