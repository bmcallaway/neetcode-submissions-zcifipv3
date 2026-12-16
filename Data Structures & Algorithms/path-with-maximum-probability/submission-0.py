class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], succProb: List[float], start_node: int, end_node: int) -> float:
        adjMap = collections.defaultdict(list)
        probs = {}

        for i in range(len(edges)):
            adjMap[edges[i][0]].append((edges[i][1], succProb[i]))
            adjMap[edges[i][1]].append((edges[i][0], succProb[i]))

        heap = [(-1, start_node)]

        while heap:
            pathProb, node = heapq.heappop(heap)
            pathProb *= -1
            if node == end_node:
                return pathProb
            if pathProb <= probs.get(node, 0):
                continue
            probs[node] = pathProb
            for nei, prob in adjMap[node]:
                heapq.heappush(heap, (-pathProb * prob, nei))

        return 0