class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = collections.defaultdict(int)
        dependencies = {i: [] for i in range(numCourses)}

        for course, pre in prerequisites:
            indegree[course] += 1
            dependencies[pre].append(course)

        q = deque()
        finished = 0
        for course in range(numCourses):
            if course not in indegree:
                q.append(course)
        print(indegree.items())   
        while q:
            course = q.popleft()
            finished += 1
            for dependent in dependencies[course]:
                indegree[dependent] -= 1
                if indegree[dependent] == 0:
                    q.append(dependent)


        
        if finished == numCourses:
            return True
        return False



