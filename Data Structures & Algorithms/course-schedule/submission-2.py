class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        possible = True
        preMap = {i: [] for i in range(numCourses)} 
        visiting = set()
        completed = set()
        for course, prereq in prerequisites:
            preMap[course].append(prereq)


        def dfs(course):
            nonlocal possible
            if course in completed:
                return
            visiting.add(course)
            for prereq in preMap[course]:
                if prereq in visiting:
                    possible = False
                    return
                dfs(prereq)
            visiting.remove(course)
            completed.add(course)

        for prereq in prerequisites:
            dfs(prereq[0])
        
        return possible