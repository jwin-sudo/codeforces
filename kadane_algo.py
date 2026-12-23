'''
arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4] # 
'''

def maximumSum(arr):
    maxSum = float("-inf")
    currentSum = 0 

    
    for i in range(len(arr)):
        currentSum = max(arr[i], currentSum + arr[i])
        maxSum = max(maxSum, currentSum)
    
    return maxSum 

arr = [5, 6, 1, -13, 1, 3] # [5, 6, 1]
print(maximumSum(arr))

# return array 
def maximumSum(arr):
    maxSum = float("-inf")
    currentSum = 0 

    start_idx = 0
    end_idx = 0 
    temp_start = 0 
    
    for i in range(len(arr)):
        if arr[i] > currentSum + arr[i]:
            temp_start = i 
            currentSum = arr[i]
        else:
            currentSum += arr[i]

        if currentSum > maxSum:
            maxSum = currentSum

            end_idx = i 
            start_idx = temp_start
    
    return arr[start_idx: end_idx + 1]

arr = [5, 6, 1, -13, 1, 3] # [5, 6, 1]
print(maximumSum(arr))
'''
Q : In this variation, you want to find a monotonically increasing subarray with the largest sum.
'''

# return array 
def maxMonotonicSum(arr):
    maxSum = float("-inf")
    currentSum = 0 

    start_idx = 0
    end_idx = 0 
    temp_start = 0 
    
    for i in range(len(arr)):

        if currentSum < 0 or (i > 0 and arr[i] <= arr[i-1]):
            temp_start = i 
            currentSum = arr[i]
        else:
            currentSum += arr[i]

        if currentSum > maxSum:
            maxSum = currentSum

            end_idx = i 
            start_idx = temp_start
    
    return arr[start_idx: end_idx + 1]

arr = [1, 3, 10, 2, 3, 4] 
# [1, 3, 10]
print(maxMonotonicSum(arr))
