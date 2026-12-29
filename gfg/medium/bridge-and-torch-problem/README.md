# Bridge and Torch

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an array **times[]** of positive distinct integers, where times[i] represents the time taken by the i-th person to cross a bridge. There are **n** people standing on one side of the bridge. They have only one torch, and the bridge cannot be crossed without it.

- The bridge can hold at most two people at a time.
- When two people cross together, they must move at the slower person's pace.
- Their crossing time is the maximum of their individual crossing times.
- The torch must be brought back whenever necessary so that the remaining people can cross the bridge.  

Find the minimum total time required for all people to cross the bridge.

 **Note:** A larger crossing time indicates a slower person.

 **Examples:** 

```
Input: times[] = [1, 2, 5, 8]
Output: 15
Explanation:
First, the persons taking 1 and 2 minutes cross the bridge, taking 2 minutes.
Then, the person taking 1 minute returns with the torch, taking 1 minute.
Next, the persons taking 5 and 8 minutes cross the bridge, taking 8 minutes.
Then, the person taking 2 minutes returns with the torch, taking 2 minutes.
Finally, the persons taking 1 and 2 minutes cross again, taking 2 minutes.
Thus, the minimum total time is 2 + 1 + 8 + 2 + 2 = 15 minutes.
``` ```
Input: times[] = [10, 20, 30]
Output: 60
Explanation: The minimum total time is 20 + 10 + 30 = 60 minutes.
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T21:00:25.832Z  

```py
class Solution:
    def minTime(self, times: list[int]) -> int:
        times.sort()
        n = len(times)
        total = 0

        while n > 3:
            option1 = times[0] + 2 * times[1] + times[n - 1]
            option2 = 2 * times[0] + times[n - 2] + times[n - 1]
            total += min(option1, option2)
            n -= 2

        if n == 3:
            total += times[0] + times[1] + times[2]
        elif n == 2:
            total += times[1]
        elif n == 1:
            total += times[0]

        return total

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/bridge-and-torch-problem/1)