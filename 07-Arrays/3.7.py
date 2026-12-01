arr = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
longest=""
previous=""
for name in arr:
    if len(name) > len(longest):
        longest = name
        name = previous
print(longest)