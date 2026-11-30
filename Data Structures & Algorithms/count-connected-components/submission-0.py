class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # 0: 1
        # 1: 0 , 2
        # 2: 1
        # 3: 4
        # 4: 3
        adjList = {i: [] for i in range(n)}
        visited = set()
        for node, neighbor in edges:
            adjList[node].append(neighbor)
            adjList[neighbor].append(node)

        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for neighbor in adjList[node]:
                dfs(neighbor)
        connected = 0
        for node in range(n):
            if node not in visited:
                dfs(node)
                connected += 1

        return connected