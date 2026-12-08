price_list = {
    'T-shirt': 19.99,
    'Jeans': 49.99,
    'Jacket': 89.99,
    'Sneakers': 59.99,
    'Hat': 15.99
    }
for key, values in price_list.items():
    values = values * 0.9
    print(f'{key}: {values}')