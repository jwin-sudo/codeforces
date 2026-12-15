"""
## Largest Element at Least Twice the Others

Given an array of integers with exactly one largest element, determine whether the largest element is at least
twice as big as every other number in the array. If it is, return its index. Otherwise, return `-1`.

Constraints:

-   The array contains at least one element
-   There is exactly one largest element (no ties for the maximum)
-   Array elements are non-negative integers

#### Examples

**Example 1**

```
Input: [3, 2, 1]

Output: -1
```

Explanation: 3 is the largest, but 3 < 2 × 2 = 4, so the condition is not satisfied.

**Example 2**

```
Input: [3, 6, 1, 0]

Output: 1
```

Explanation: 6 is the largest, at index 1. It is at least twice as big as all the others: 6 ≥ 2 × 3, 6 ≥ 2 × 1, and 6 ≥ 2 × 0.

**Example 3**

```
Input: [1, 2, 4]

Output: 2
```

Explanation: 4 is the largest, at index 2. 4 = 2 × 2, which satisfies "at least twice as big."

#### Signature

largestNumberArray(array: List<Integer>) -> Integer

EXPLORE
- Array not sorted
- Array can have one element => return -1

BRAINSTORM

Approach 1: Sort and compare adjacent
-------------------------------------

Only need to compare largest and second largest

Runtime: O(n log n)
Space: O(n)

Approach 2: One pass to find largest and second largest
-------------------------------------------------------

Only compare largest and second largest

Runtime: O(n)
Space: O(1)

secondLargest = -Infinity
largest = -Infinity

if num > largest

else num > second_largest

largest >= 2 * secondLargest ? largest (index) : -1
"""


def largest_element_at_least_twice(arr):
    arr_tpl = [(num, idx) for idx, num in enumerate(arr)]
    print(arr_tpl)

    sorted_arr_tpl = sorted(arr_tpl, key=lambda x: x[0])

    print(sorted_arr_tpl)

    secondLargest = float("-inf")
    firstLargest = float("-inf")

    for item in sorted_arr_tpl:

        if item[0] > firstLargest:
            secondLargest = firstLargest
            firstLargest = item[0]
            continue

        if item[0] < firstLargest and (
            secondLargest is not None and item[0] > secondLargest
        ):
            secondLargest = item[0]

    if (
        secondLargest is not None
        and secondLargest > 0
        and firstLargest >= secondLargest * 2
    ):
        return arr.index(firstLargest)
    else:
        return -1


arr = [3, 6, 1, 0]

print(largest_element_at_least_twice(arr))

arr = [1, 2, 4]

print(largest_element_at_least_twice(arr))  # 2

arr = [3, 2, 1]

print(largest_element_at_least_twice(arr))  # -1
