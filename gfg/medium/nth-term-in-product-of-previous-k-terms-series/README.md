# Nth Term of Product Sequence

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an integer **n** and an array **arr[]** of size **k,** representing the first k terms of a sequence, find the term **F(n)**. Each subsequent term is defined as the product of the previous k terms.

The sequence is defined as follows:

- F(i) = arr[i], for 0 ≤ i < k.
- F(i) = F(i - 1) × F(i - 2) ×... × F(i - k), for i ≥ k.

Here, F(i) represents the term at index i. Since the answer can be very large, return it modulo 109 + 7.

 **Note:** The sequence follows zero-based indexing.

### Examples:
```
Input: n = 5, arr[] = [1, 2]
Output: 32
Explanation: Each term is the product of the previous two terms. The sequence is [1, 2, 2, 4, 8, 32]. Therefore, F5 = 32.
``` ```
Input: n = 5, arr[] = [1, 2, 3]
Output: 648
Explanation: Each term is the product of the previous three terms. The sequence is [1, 2, 3, 6, 36, 648]. Therefore, F5 = 648.
``` ```
Input: n = 7, arr[] = [2, 3]
Output: 408146688
Explanation: The sequence is [2, 3, 6, 18, 108, 1944, 209952, 408146688]. Therefore, F7 = 408146688.
```

## Solution

**Language:** Python  
**Runtime:** 0.22 s  
**Memory:** N/A  
**Submitted:** 2026-12-24T20:15:12.219Z  

```py
class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        MOD = 10**9 + 7
        k = len(arr)

        if n < k:
            return arr[n] % MOD

        in_stack = []
        out_stack = []

        def push(val: int) -> None:
            val %= MOD
            prod = val if not in_stack else (in_stack[-1][1] * val) % MOD
            in_stack.append((val, prod))

        def pop() -> None:
            if not out_stack:
                while in_stack:
                    val, _ = in_stack.pop()
                    prod = val if not out_stack else (out_stack[-1][1] * val) % MOD
                    out_stack.append((val, prod))
            out_stack.pop()

        for num in arr:
            push(num)

        curr = 0
        for _ in range(k, n + 1):
            in_prod = in_stack[-1][1] if in_stack else 1
            out_prod = out_stack[-1][1] if out_stack else 1
            curr = (in_prod * out_prod) % MOD
            pop()
            push(curr)

        return curr

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/nth-term-in-product-of-previous-k-terms-series/1)