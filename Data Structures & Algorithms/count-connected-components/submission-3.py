class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        par = [i for i in range(n)]
        # = [0 1 2 3 4]
        # = [1 1 2 3 4]
        # = [1 2 2 4 4]
        def find(x):
            if par[x] != x:
                par[x] = find(par[x]) 
            return par[x]
        
        def join(u, v):
            par[find(u)] = find(v)

        for u, v in edges:
            join(u, v)

        res = 0
        print(par)
        for idx, val in enumerate(par):
            if idx == val:
                res += 1
        
        return res

        
