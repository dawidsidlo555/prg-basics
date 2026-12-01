arr=[15, 8, 31, 47, 2, 19]
sum=0
count=0
while count < len(arr):
    sum += arr[count]
    count += 1
result = sum / len(arr)
print(result)