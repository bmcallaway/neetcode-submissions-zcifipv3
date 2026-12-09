class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cache = [-1] * len(cost)

        def costs(pos):
            if pos >= len(cost):
                return 0
            if cache[pos] != -1:
                return cache[pos]
            cache[pos] = cost[pos] + min(costs(pos + 1), costs(pos + 2))
            return cache[pos]

        return min(costs(0), costs(1))