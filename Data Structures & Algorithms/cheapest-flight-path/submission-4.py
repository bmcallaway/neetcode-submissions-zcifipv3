class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjMap = collections.defaultdict(list)
        costs = {}

        for leaving, landing, cost in flights:
            adjMap[leaving].append((landing, cost))
        print(adjMap)
            # cost, src, stops
        heap = [(0, src, -1)]
        # (0, 0, -1) | (1, 1, 0) | (2, 2, 1) | (3, 3, 2) | (5, 2, 0) |
        while heap:
            pathCost, landing, stops = heapq.heappop(heap)
            #print("issue?", landing, stops)
            if stops > k:
                continue
            if landing == dst:
                return pathCost
            if pathCost >= costs.get((landing, stops), float("inf")): continue
            costs[landing, stops] = pathCost
            for target, cost in adjMap[landing]:
                print(pathCost + cost, target, stops + 1)
                heapq.heappush(heap, (pathCost + cost, target, stops + 1))
        
        return -1

        #          