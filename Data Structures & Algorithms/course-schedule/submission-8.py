class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        taken = set()
        path = set()

        adjMap = {i: [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            adjMap[course].append(prereq)

        print(adjMap)
#prerequisites=[[0,1],[1,0]]
#{0: [1], 1: [0]}
# taken = 
# path = 

        possible = True
        def dfs(course):
            nonlocal possible
            if course in taken:
                return 
            path.add(course)
            for prereq in adjMap[course]:
                if prereq in path:
                    possible = False
                    return 
                dfs(prereq)
            path.remove(course)
            taken.add(course)
            return 

        for course, prereq in prerequisites:
            dfs(course)
            path = set()
        
        return possible


            #           4
            #           |\
            #           1 2
            #           |/
            #           3 


