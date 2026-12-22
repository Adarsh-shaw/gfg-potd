from collections import deque
class Solution:

  def largestPermutation(self, arr: list[int]) -> list[int]:
    if not arr:
      return []

    dq = deque([arr[0]])
    for num in arr[1:]:
      if num >= dq[0]:
        dq.appendleft(num)
      else:
        dq.append(num)

    return list(dq)
