import re

pattern = r'\d{3}-\d{3}-\d{4}'
with open('alice.txt', 'r') as file:
    content = file.read()
for pattern in content:
    print(pattern)