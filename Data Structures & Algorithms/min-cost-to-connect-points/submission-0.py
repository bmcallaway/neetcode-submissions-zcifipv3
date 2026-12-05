class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        edges = collections.defaultdict(list)
        pars = {}
        size = {}
        for i in range(len(points)):
            pars[(points[i][0], points[i][1])] = (points[i][0], points[i][1])
            size[(points[i][0], points[i][1])] = 1
            for j in range(len(points)):
                if j == i:
                    continue
                weight = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                edges[(points[i][0], points[i][1])].append([points[j][0], points[j][1], weight])
            

        def find(x):
            if x != pars[x]:
                return find(pars[x])
            else: return x
        
        def join(u, v):
            uPar, vPar = find(u), find(v)
            if uPar == vPar:
                return False
            uSize, vSize = size[uPar], size[vPar]

            if uSize < vSize:
                uPar, vPar = vPar, uPar

            pars[vPar] = uPar
            size[uPar] += vSize
            return True
        all_edges = []

        for source, neighbors in edges.items():
            for dest_x, dest_y, weight in neighbors:
                destination = (dest_x, dest_y)
                all_edges.append((source, destination, weight))
        totalCost = 0
        for u, v, weight in sorted(all_edges, key=lambda edge: edge[2]):
            if join(u, v):
                totalCost += weight

        return totalCost


