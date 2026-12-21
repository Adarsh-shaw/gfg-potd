# Total Point Counts from Intervals

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer **n** representing the number of points numbered from **0** to **n - 1** and a 2D array **intervals[][]**, where each intervals[i] = [l, r, count] represents an operation that adds count to every point in the range [l, r] (inclusive).

Initially, the count at each point is 0. Return an array of size n containing the total count at each point after applying all the given operations.

 **Examples:** 

```
Input: n = 5, intervals[][] = [[0, 1, 9], [1, 3, 5], [2, 4, 7]]
Output: [9, 14, 12, 12, 7]
Explanation: Initially, all points have a count of 0.
Interval [0, 1, 9] updates the counts to [9, 9, 0, 0, 0].
Interval [1, 3, 5] updates the counts to [9, 14, 5, 5, 0].
Interval [2, 4, 7] updates the counts to [9, 14, 12, 12, 7].
``` ```
Input: n = 4, intervals[][] = [[0, 2, 2], [1, 3, 3]]
Output: [2, 5, 5, 3]
Explanation: Initially, all points have a count of 0. 
Interval [0, 2, 2] updates the counts to [2, 2, 2, 0]. 
Interval [1, 3, 3] updates the counts to [2, 5, 5, 3].
```

## Solution

**Language:** Python  
**Runtime:** 0.17 s  
**Memory:** N/A  
**Submitted:** 2026-12-21T19:14:25.346Z  

```py
class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        diff = [0] * (n + 1)

        for l, r, count in intervals:
            diff[l] += count
            if r + 1 < n:
                diff[r + 1] -= count

        ans = [0] * n
        running = 0
        for i in range(n):
            running += diff[i]
            ans[i] = running

        return ans

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/total-point-counts-from-intervals/1)