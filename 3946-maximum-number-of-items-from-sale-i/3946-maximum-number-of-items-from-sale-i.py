
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        weight = [1] * n

        for i in range(n):
            for j in range(n):
                if i != j and items[j][0] % items[i][0] == 0:
                    weight[i] += 1

        groups = [[] for _ in range(1501)]

        for i in range(n):
            factor, price = items[i]
            groups[price].append(weight[i])

        NEG = -10**9

        dp = [NEG] * (budget + 1)
        dp[0] = 0

        ans = 0

        for p in range(1500, 0, -1):
            if not groups[p]:
                continue

            with_min = [NEG] * (budget + 1)

            for w in groups[p]:
                for c in range(budget, p - 1, -1):
                    if dp[c - p] != NEG:
                        with_min[c] = max(
                            with_min[c],
                            dp[c - p] + w
                        )

                    if with_min[c - p] != NEG:
                        with_min[c] = max(
                            with_min[c],
                            with_min[c - p] + w
                        )

            for c in range(budget + 1):
                if with_min[c] != NEG:
                    ans = max(
                        ans,
                        with_min[c] + (budget - c) // p
                    )

            for w in groups[p]:
                for c in range(budget, p - 1, -1):
                    if dp[c - p] != NEG:
                        dp[c] = max(dp[c], dp[c - p] + w)

        return ans

