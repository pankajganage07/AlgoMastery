"""
Task 36: Course Schedule

Given the total number of courses num_courses and a list of prerequisite pairs prerequisites, return True if it is possible to finish all courses. Each prerequisite is a pair [a, b] meaning to take course a you must first take course b. Courses are 0-indexed.

Example:
    course_schedule(num_courses=2, prerequisites=[[1,0]]) -> True
    course_schedule(num_courses=2, prerequisites=[[1,0],[0,1]]) -> False

Args:
    num_courses (int): Total number of courses (0-indexed)
    prerequisites (list[list[int]]): List of prerequisite pairs (0-indexed)

Returns:
    bool: True if possible to finish all courses, False otherwise
"""
from collections import defaultdict, deque

def course_schedule(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """
    Course Schedule.

    Args:
        num_courses (int): Total number of courses (0-indexed)
        prerequisites (list[list[int]]): List of prerequisite pairs (0-indexed)

    Returns:
        bool: True if possible to finish all courses, False otherwise
    """
    # get adjlist representation
    adj_list = defaultdict(list)
    indegree = [0]* num_courses
    for pair in prerequisites:
        adj_list[pair[1]].append(pair[0])
        indegree[pair[0]] += 1
    
    queue = deque()
    for i in range(num_courses):
        if indegree[i] == 0:
            queue.append(i)

    cnt = 0
    while queue:
        curr = queue.popleft()
        cnt += 1

        for adj in adj_list[curr]:
            indegree[adj] -= 1
            if indegree[adj] == 0:
                queue.append(adj)
    return cnt == num_courses
