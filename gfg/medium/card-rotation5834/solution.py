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
