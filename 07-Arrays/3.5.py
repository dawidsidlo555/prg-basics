arr = [15, 8, 31, 47, 2, 19]
sum=0
count=0
for i in arr:
    if count < len(arr):
       sum += i
       count += 1
    result = sum / len(arr)
print(result)