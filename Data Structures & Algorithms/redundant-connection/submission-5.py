class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # 1 -> 2 -> 3 -> 4
        pars = [i for i in range(1, len(edges) + 1)]
        size = [1] * (len(edges) + 1)



        def find(x):
            if x != pars[x - 1]:
                return find(pars[x - 1])
            else:
                return x

        def join(u, v):
            if find(u) == find(v):
                return False
            uSize = size[find(u)]
            vSize = size[find(v)]
            if uSize < vSize:
                pars[find(u) - 1] = find(v)
                size[find(v)] += uSize
            else:
                pars[find(v) - 1] = find(u)
                size[find(u)] += vSize
            return True


        

        for u, v in edges:
            if not join(u, v):
                return [u, v]



