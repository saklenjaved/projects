arr = [1, 2, 4, 6]
result = []

for i in range(len(arr)):
    product = 1
    
    for j in range(len(arr)):
        if i != j:
            product *= arr[j]
        
    result.append(product)
    
print(result)

