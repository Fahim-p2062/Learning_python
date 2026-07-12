def linear_search(arr,target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

number = [10,50,30,40,70]
target_num = 70

result = linear_search(number,target_num)
if result != -1:
    print(f"The number{target_num} has found at index {result}") # Here i am using f string that consider {value} value as a string 
    # if i use normal string rather than f string the number index number cannot be printed 
else:
    print("The number was not found")