def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high)  

        if arr[mid] == target:
            return mid
        
        elif arr[mid] < target:
            low = mid + 1
            
        else:
            high = mid - 1
            
    return -1

dataset = [10, 11, 18, 23]
target = 18

result = binary_search(dataset, target)
print(result)