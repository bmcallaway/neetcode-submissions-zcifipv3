class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        indegree = collections.defaultdict(int)
        dependencies = {i: [] for i in range(numCourses)}

        for course, pre in prerequisites:
            indegree[course] += 1
            dependencies[pre].append(course)

        q = deque()

        for num in range(numCourses):
            if num not in indegree:
                q.append(num)
        finished = 0
        res = []
        while q:
            course = q.popleft()
            finished += 1
            res.append(course)
            for dependent in dependencies[course]:
                indegree[dependent] -= 1
                if indegree[dependent] == 0:
                    q.append(dependent)
        
        if finished < numCourses:
            return []
        return res


