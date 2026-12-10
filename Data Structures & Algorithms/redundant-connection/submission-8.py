class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        pars = [i for i in range(1, len(edges) + 1)]
        rank = [1] * (len(edges) + 1)

        def find(x):
            if x != pars[x - 1]:
                return find(pars[x - 1])
            return x

        def union(u, v):
            parU, parV = find(u), find(v)
            if parU == parV:
                return False
            sizeU, sizeV = rank[parU], rank[parV]
            if sizeV < sizeU:
                parU, parV = parV, parU
            pars[parU - 1] = parV
            rank[parV] += sizeU
            return True
        
        for u, v in edges:
            if not union(u, v):
                print(pars, rank)
                return [u, v]

        print(pars, rank)

