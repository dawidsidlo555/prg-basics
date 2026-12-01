arr = [-15,8,-31,47,-2,19]
count=0
max=0
min=0
previous=0
while count < len(arr):
    if arr[count] > previous and arr[count] > max:
        arr[count] 
    if arr[count] < previous and arr[count] < min:
        arr[count] 
    count+=1
print(min,max)