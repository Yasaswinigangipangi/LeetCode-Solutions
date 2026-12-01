class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a * b // gcd(a, b)
        ac = a * c // gcd(a, c)
        bc = b * c // gcd(b, c)
        abc = ab * c // gcd(ab, c)
        lo, hi = 1, 2 * 10**9
        while lo < hi:
            m = (lo + hi) >> 1
            if m // a + m // b + m // c - m // ab - m // ac - m // bc + m // abc >= n:
                hi = m
            else:
                lo = m + 1
        return lo