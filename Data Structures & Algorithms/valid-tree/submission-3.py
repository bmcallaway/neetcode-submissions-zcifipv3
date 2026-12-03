class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        par = [i for i in range(n)]
        # 0 0 2 3 4

        def find(x):
            if par[x] != x:
                return find(par[x])
            else:
                return par[x]

        def join(u, v):
            if find(u) == find(v):
                return False
            par[find(v)] = find(u)
            return True


        for u, v in edges:
            if not join(u, v):
                return False
        
        print(par)
        graphs = 0
        for i, parent in enumerate(par):
            if i == parent:
                graphs += 1
        print("graphs:", graphs)
        if graphs != 1:
            return False
                

        return True

#                   0 
#                  /|\
#                 3 1 2
#                   |
#                   4
       


