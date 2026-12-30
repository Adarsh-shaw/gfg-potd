# Initial Arrangement of Cards

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given **n** cards numbered from **1** to **n**, find an initial arrangement of these cards such that the following process removes the cards in the order 1, 2, 3, …, n.

Do the following for every number k from 1 to n:

- Move the first k cards one at a time. Each time, take the card from the front and place it at the back of the deck.
- After performing these k moves, remove the card at the front of the deck.
- The removed card must be equal to k. If it is, continue to the next value of k. Otherwise, the arrangement is invalid.

Return the initial arrangement of the cards.

 **Note:** Exactly one valid arrangement exists for every n.

 **Examples:** 

```
Input: n = 4
Output: [2, 1, 4, 3]
Explanation:
We initially have [2, 1, 4, 3]
Step1, we move the first card to the end. Deck now is: [1, 4, 3, 2]
Step2, we get 1. Hence we remove it. Deck now is: [4, 3, 2]
Step3, we move the 2 front cards one by one to the end ([4, 3, 2] -> [3, 2, 4] -> [2, 4, 3]). Deck now is: [2, 4, 3]
Step4, we get 2. Hence we remove it. Deck now is: [4, 3]
Step5, we move the first 3 cards, [4, 3] -> [3, 4] -> [4, 3] -> [3, 4]. Deck now is: [3, 4] 
Step6, we get 3. Hence we remove it. Deck now is: [4]. Finally, we're left with a single card and thus, we stop. 
``` ```
Input: n = 3
Output: [3, 1, 2]
Explanation:
We initially have [3, 1, 2]
Step1, we move the first card to the end. Deck now is: [1, 2, 3]
Step2, we get 1. Hence we remove it. Deck now is: [2, 3]
Step3, we move the 2 front cards one by one to the end ([2, 3] -> [3, 2] -> [2, 3]). Deck now is: [2, 3]
Step4, we get 2. Hence we remove it. Deck now is: [3]. Finally, we're left with single card and thus, we stop.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-30T19:09:12.099Z  

```py
class Solution:
    def rotation(self, n: int) -> list[int]:
        bit = [i & -i for i in range(n + 1)]

        max_step = 1 << (n.bit_length() - 1)
        res = [0] * n
        pos = 0
        rem = n

        for k in range(1, n + 1):
            pos = (pos + k) % rem
            target = pos + 1

            idx = 0
            step = max_step
            while step:
                nxt = idx + step
                if nxt <= n and bit[nxt] < target:
                    target -= bit[nxt]
                    idx = nxt
                step >>= 1

            slot = idx + 1
            res[slot - 1] = k

            i = slot
            while i <= n:
                bit[i] -= 1
                i += i & -i

            rem -= 1

        return res

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/card-rotation5834/1)