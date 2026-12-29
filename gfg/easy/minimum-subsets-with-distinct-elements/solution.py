from collections import Counter


class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        freq = Counter(arr)
        return max(freq.values())
