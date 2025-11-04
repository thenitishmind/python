"""
Day 74: Course Schedule
Program: Check if can finish all courses (topological sort)
"""

def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    
    queue = []
    for i in range(num_courses):
        if indegree[i] == 0:
            queue.append(i)
    
    count = 0
    while queue:
        course = queue.pop(0)
        count += 1
        
        for neighbor in graph[course]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return count == num_courses

if __name__ == "__main__":
    num_courses = 4
    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    print(f"Can finish: {can_finish(num_courses, prerequisites)}")

