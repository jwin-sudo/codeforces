"""
## Binary Search for Closest Element

Given a sorted array of integers and a target value, return the element in the array that is closest to the
target.

Rules:

-   If two elements are equally close to the target, return the smaller one.
-   If the array is empty, return `-1`.

Constraints:

-   The array is sorted in ascending order.
-   The array may contain negative numbers and duplicates.

#### Examples

**Example 1**

```
Input: array = [1, 3, 5, 7], target = 6

Output: 5
```

Explanation: Both 5 and 7 have a distance of 1 from the target 6. Since they are equally close, return the
smaller value (5).

**Example 2**

```
Input: array = [1, 2, 4, 5, 6, 6, 8, 9], target = 7

Output: 6
```

Explanation: 6 has distance 1 and 8 has distance 1. Return the smaller value (6).

**Example 3**

```
Input: array = [1, 4, 6], target = 2

Output: 1
```

Explanation: 1 has distance 1 from the target, while 4 has distance 2. Return 1.

**Example 4**

```
Input: array = [], target = 5

Output: -1
```

Explanation: The array is empty, so return -1.

#### Signature

binarySearchClosest(array: List<Integer>, target: Integer) -> Integer

EXPLORE

- Can contain duplicates
- Equidistant values should return the min value

BRAINSTORM

lo = min
hi = max

while low <= hi
  mid = of min and max

  if array[mid] == target
    return array[mi]
  if array[mid] < target
    low = mid + 1
  if array[mid] > target
    hi = mid - 1

if hi < 0
  return array[lo]

if lo >= lengthOfArray
  return array[hi]

check diff between high and low and return value that is lower

target = 10

  [1, 2, 3, 4, 5]
                   l
               h
"""


def closetDifference(arr: list[int], target) -> int:
    if len(arr) == 0:
        return -1
    low = 0
    high = len(arr) - 1

    res = None

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return arr[mid]
        if arr[mid] < target:
            low = mid + 1

        if arr[mid] > target:
            high = mid - 1

    if high < 0:
        return arr[low]

    if low > len(arr):
        return arr[high]

    upperbound_diff = abs(target - arr[low])
    lowerbound_diff = abs(target - arr[high])

    if lowerbound_diff <= upperbound_diff:
        return arr[high]
    else:
        return arr[low]


array = [1, 4, 6]

target = 2

print(closetDifference(array, target))  # 1


array_2 = []
target = 5

print(closetDifference(array_2, target))  # -1

array_3 = [1, 2, 4, 5, 6, 6, 8, 9]
target = 7

print(closetDifference(array_3, target))  # 6
