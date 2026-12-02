class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()

        adjList = {i: [] for i in range(n)}

        for node, neighbor in edges:
            adjList[node].append(neighbor)
            adjList[neighbor].append(node)

        def dfs(node):
            if node in visited:
                return
            visited.add(node)
            for neighbor in adjList[node]:
                dfs(neighbor)
        res = 0
        for node in range(n):
            if node not in visited:
                res += 1
                dfs(node)

        return res