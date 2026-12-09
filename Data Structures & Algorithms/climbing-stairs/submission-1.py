class Solution:
    def climbStairs(self, n: int) -> int:
        cache = [-1] * n


        def distinctWays(pos):
            if pos == n:
                return 1
            if pos > n:
                return 0
            if cache[pos] != -1:
                return cache[pos]
            cache[pos] = distinctWays(pos + 1) + distinctWays(pos + 2)
            return cache[pos]
        
        return distinctWays(0)

