# Zadanie 8.6: koszt paliwa zużytego na transport towaru.

distance = int(input('Enter distance in km: '))  # Wczytujemy długość trasy w kilometrach jako liczbę całkowitą.
fuel_price = float(input('Enter fuel price per liter: '))  # Wczytujemy cenę jednego litra paliwa jako liczbę zmiennoprzecinkową.
fuel_consumption = float(input('Enter fuel consumption in liters per 100 km: '))  # Wczytujemy średnie spalanie pojazdu w litrach na 100 km.
total_fuel_consumption = distance / 100 * fuel_consumption  # Obliczamy całkowitą ilość zużytego paliwa na pokonanie całej trasy.
total_cost = total_fuel_consumption * fuel_price  # Mnożymy całkowite zużycie paliwa przez cenę jednostkową, aby uzyskać koszt.
print(f'Total fuel consumption: {total_fuel_consumption:.2f} liters')  # Wyświetlamy całkowite zużycie paliwa z dokładnością do dwóch miejsc po kropce.
print(f'Total transport cost: {total_cost:.2f}')  # Wyświetlamy całkowity koszt transportu zaokrąglony do dwóch miejsc po kropce.