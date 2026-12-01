
###
# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('Last value', arr[4])
print('Last but one value', arr[len(arr)-1])
print('sum of the first and last value', arr[0+(len(arr)-1)])
print('Midlle value', arr[(len(arr)-1)%2])
print('all array values separated by single space', arr[" ".join()])