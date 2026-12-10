class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        path = set()
        taken = set()

        prereqs = {i: [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            prereqs[course].append(prereq)

        print(prereqs)

        def dfs(course):
            if course in taken:
                return True

            path.add(course)

            for prereq in prereqs[course]:
                if prereq in path:
                    return False
                if not dfs(prereq):
                    return False
            path.remove(course)
            taken.add(course)
            return True

        for course, pre in prerequisites:
            if not dfs(course):
                return False
        
        return True
