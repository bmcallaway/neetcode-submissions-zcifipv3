class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        
        pars = [i for i in range(len(isConnected))]
        size = [1] * (len(isConnected))
        # 1 1 2
        def find(x):
            if x != pars[x]:
                return find(pars[x])
            else: return x

        def join(u, v):
            if find(u) == find(v):
                return
            uSize = size[find(u)]
            vSize = size[find(v)]
            if uSize <= vSize:
                pars[find(u)] = find(v)
            else: pars[find(v)] = find(u)

        for row in range(len(isConnected)):
            for col in range(len(isConnected[0])):
                if isConnected[row][col] == 1: join(row, col)
        print(pars)
        res = 0

        for i, par in enumerate(pars):
            if i == par:
                res += 1

        return res
