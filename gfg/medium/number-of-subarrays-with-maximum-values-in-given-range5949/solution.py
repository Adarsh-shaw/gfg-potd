class Solution:
    def countSubarrays(self, arr, l, r):
        def count_at_most(bound):
            total = 0
            streak = 0
            for num in arr:
                if num <= bound:
                    streak += 1
                    total += streak
                else:
                    streak = 0
            return total

        return count_at_most(r) - count_at_most(l - 1)
