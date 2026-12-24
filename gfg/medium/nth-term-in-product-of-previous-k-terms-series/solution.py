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
