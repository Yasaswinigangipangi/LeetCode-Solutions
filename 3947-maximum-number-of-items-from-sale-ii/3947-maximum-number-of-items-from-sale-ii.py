class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        freq = [0] * (n + 1)

        for factor, price in items:
            freq[factor] += 1

        gain = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                gain[i] += freq[j]
            gain[i] -= 1

        min_price = min(price for factor, price in items)

        groups = []

        for factor, price in items:
            if price < 2 * min_price and gain[factor] > 0:
                groups.append((price, gain[factor]))

        groups.sort()

        count = 0

        for price, available in groups:
            buy = min(available, budget // price)
            count += buy
            budget -= buy * price

        return 2 * count + budget // min_price