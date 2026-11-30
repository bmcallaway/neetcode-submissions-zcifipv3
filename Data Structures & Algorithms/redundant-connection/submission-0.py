class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # 1: 2, 3
        # 2: 1, 4
        # 3: 1, 4
        # 4: 2, 3

        visited = set()
        completed = set()
        adjList = {i: [] for i in range(1, len(edges) + 1)}

        def dfs(node, parent):
            if node in visited:
                return False
            visited.add(node)
            for neighbor in adjList[node]:
                if neighbor == parent:
                    continue
                
                if not dfs(neighbor, node):
                    return False
            return True

        for node, neighbor in edges:
            adjList[node].append(neighbor)
            adjList[neighbor].append(node)
            if not dfs(node, neighbor):
                return [node, neighbor]
            visited = set()
