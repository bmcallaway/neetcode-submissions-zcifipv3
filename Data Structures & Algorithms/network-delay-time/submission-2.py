class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjMap = collections.defaultdict(list)
        costs = {}
        for src, dst, time in times:
            adjMap[src].append((time, dst))


        heap = [(0, k)]
        while heap:
            for _ in range(len(heap)):
                pathCost, node = heapq.heappop(heap)
                if pathCost >= costs.get(node, float("inf")):
                    continue
                costs[node] = pathCost
                for cost, nei in adjMap[node]:
                    heapq.heappush(heap, (pathCost + cost, nei))
                if len(costs) == n:
                    return pathCost

        return -1