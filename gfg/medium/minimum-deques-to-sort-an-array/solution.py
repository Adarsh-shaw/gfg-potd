class Solution:
    def minDeques(self, arr: list[int]) -> int:
        n = len(arr)
        if n <= 1:
            return n

        # Sort original indices by their corresponding values in arr
        indices = sorted(range(n), key=lambda i: arr[i])

        count = 1
        increasing = False

        for i in range(1, n):
            if indices[i] > indices[i - 1]:
                increasing = True
            elif increasing:
                # Decreased after increasing -> start a new deque
                count += 1
                increasing = False

        return count
