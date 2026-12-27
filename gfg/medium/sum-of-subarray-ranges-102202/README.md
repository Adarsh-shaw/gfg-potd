# Sum of Subarray Ranges

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer array **arr[]**, find the sum of the ranges of all possible non-empty subarrays.

The range of a subarray is defined as the difference between its maximum and minimum elements (i.e., maximum - minimum).

 **Note:** The sum of all subarray ranges is guaranteed to fit in a 32-bit signed integer.

 **Examples:** 

```
Input: arr[] = [1, 2, 3]
Output: 4
Explanation: All possible non-empty subarrays and their corresponding ranges are:
[1] -> 1 - 1 = 0
[2] -> 2 - 2 = 0
[3] -> 3 - 3 = 0
[1, 2] -> 2 - 1 = 1
[2, 3] -> 3 - 2 = 1
[1, 2, 3] -> 3 - 1 = 2 Therefore, the sum of all subarray ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.
``` ```
Input: arr[] = [-32, 0, -2, 72]
Output: 318
Explanation: All possible non-empty subarrays and their corresponding ranges are:
[-32] -> -32 - (-32) = 0
[0] -> 0 - 0 = 0 [-2] -> -2 - (-2) = 0 [72] -> 72 - 72 = 0 [-32, 0] -> 0 - (-32) = 32 [0, -2] -> 0 - (-2) = 2 [-2, 72] -> 72 - (-2) = 74 [-32, 0, -2] -> 0 - (-32) = 32 [0, -2, 72] -> 72 - (-2) = 74 [-32, 0, -2, 72] -> 72 - (-32) = 104 Therefore, the sum of all subarray ranges is 0 + 0 + 0 + 0 + 32 + 2 + 74 + 32 + 74 + 104 = 318.
```

## Solution

**Language:** Python  
**Runtime:** 0.4 s  
**Memory:** N/A  
**Submitted:** 2026-12-27T19:32:36.228Z  

```py
class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        def sum_subarray_mins() -> int:
            stack = []
            left = [0] * n
            right = [0] * n

            # Previous smaller or equal (handles duplicates cleanly)
            for i in range(n):
                while stack and arr[stack[-1]] > arr[i]:
                    stack.pop()
                left[i] = i + 1 if not stack else i - stack[-1]
                stack.append(i)

            # Next strictly smaller
            stack.clear()
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] >= arr[i]:
                    stack.pop()
                right[i] = n - i if not stack else stack[-1] - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        def sum_subarray_maxs() -> int:
            stack = []
            left = [0] * n
            right = [0] * n

            # Previous greater or equal
            for i in range(n):
                while stack and arr[stack[-1]] < arr[i]:
                    stack.pop()
                left[i] = i + 1 if not stack else i - stack[-1]
                stack.append(i)

            # Next strictly greater
            stack.clear()
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] <= arr[i]:
                    stack.pop()
                right[i] = n - i if not stack else stack[-1] - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        return sum_subarray_maxs() - sum_subarray_mins()

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-subarray-ranges--102202/1)