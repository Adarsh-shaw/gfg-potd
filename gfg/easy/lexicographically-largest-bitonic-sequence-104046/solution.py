class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        k = r - l + 1
        if n < 3 or n > 2 * k - 1:
            return [-1]

        dec = min(k - 1, n - 2)
        inc = n - 1 - dec

        res = list(range(r - inc, r))
        res.append(r)
        res.extend(range(r - 1, r - dec - 1, -1))
        return res
