# Split into Sorted Subsequences

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an **arr** [] of integers, partition the array into the minimum number of subsequences such that every subsequence is strictly decreasing. Return the minimum number of subsequences required.

 **Note:** A subsequence is formed by deleting zero or more elements from the array without changing the relative order of the remaining elements.

 **Examples:** 

```
Input: arr[] = [3, 5, 1, 2]
Output: 2
Explanation: We can split the array into two subsequences. [3, 1], [5, 2] Both are strictly decreasing subsequence.

``` ```
Input: arr[] = [3, 3, 3]
Output: 3
Explanation: We need strictly decreasing subsequences so 3 subsequence is required i.e. [3], [3] and [3].

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-31T19:15:00.246Z  

```py
from bisect import bisect_right


class Solution:
    def minDecreasingSub(self, arr):
        tails = []
        for x in arr:
            idx = bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
            else:
                tails[idx] = x
        return len(tails)

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/split-into-subsequences/1)