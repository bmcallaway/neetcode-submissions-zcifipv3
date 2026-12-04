class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjMap = {i: [] for i in range(1, n + 1)}
       
        for start, end, time in times:
            adjMap[start].append((end, time))

        print(adjMap)
        heap = []

        heapq.heappush(heap, (0, k))
        dist = {}
        dist[k] = 0
        while heap:
            for _ in range(len(heap)):
                cost, node = heapq.heappop(heap)
                for target, targetCost in adjMap[node]:
                    if cost + targetCost < dist.get(target, float("inf")):
                        dist[target] = cost + targetCost
                        heapq.heappush(heap, (cost + targetCost, target))
    
        return -1 if len(dist) < n else max(dist.values())

