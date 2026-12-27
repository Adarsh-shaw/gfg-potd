class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        n = len(arr)

        def sum_subarray_mins() -> int:
            stack = []
            left = [0] * n
            right = [0] * n

            # Previous smaller or equal (handles duplicates cleanly)
            for i in range(n):
                while stack and arr[stack[-1]] > arr[i]:
                    stack.pop()
                left[i] = i + 1 if not stack else i - stack[-1]
                stack.append(i)

            # Next strictly smaller
            stack.clear()
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] >= arr[i]:
                    stack.pop()
                right[i] = n - i if not stack else stack[-1] - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        def sum_subarray_maxs() -> int:
            stack = []
            left = [0] * n
            right = [0] * n

            # Previous greater or equal
            for i in range(n):
                while stack and arr[stack[-1]] < arr[i]:
                    stack.pop()
                left[i] = i + 1 if not stack else i - stack[-1]
                stack.append(i)

            # Next strictly greater
            stack.clear()
            for i in range(n - 1, -1, -1):
                while stack and arr[stack[-1]] <= arr[i]:
                    stack.pop()
                right[i] = n - i if not stack else stack[-1] - i
                stack.append(i)

            return sum(arr[i] * left[i] * right[i] for i in range(n))

        return sum_subarray_maxs() - sum_subarray_mins()
