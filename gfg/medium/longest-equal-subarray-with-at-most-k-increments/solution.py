from collections import deque


class Solution:
    def longestEqualK(self, arr, k):
        dq = deque()  # stores indices with decreasing arr values
        left = 0
        window_sum = 0
        ans = 0

        for right, val in enumerate(arr):
            window_sum += val

            while dq and arr[dq[-1]] <= val:
                dq.pop()
            dq.append(right)

            while arr[dq[0]] * (right - left + 1) - window_sum > k:
                window_sum -= arr[left]
                if dq[0] == left:
                    dq.popleft()
                left += 1

            curr_len = right - left + 1
            if curr_len > ans:
                ans = curr_len

        return ans
