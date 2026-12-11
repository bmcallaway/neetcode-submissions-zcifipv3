class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parents = [i for i in range(n)]
        size = [1] * n

        def find(x):
            if x != parents[x]:
                parent = find(parents[x])
            else: parent = x
            return parent

        def join(u ,v):
            uPar, vPar = find(u), find(v)
            if uPar == vPar:
                return
            uSize = size[uPar]
            vSize = size[vPar]
            if vSize > uSize:
                vSize, uSize = uSize, vSize
            
            parents[vPar] = uPar
            size[uPar] += vSize
            return

        for u, v in edges:
            join(u, v)

        res = 0
        for i, par in enumerate(parents):
            if i == par:
                res += 1

        return res