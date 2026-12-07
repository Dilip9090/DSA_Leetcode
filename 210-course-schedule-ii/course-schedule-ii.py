class Solution(object):
    def findOrder(self, num, pre):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: List[int]
        """
        n = num
        adj = [[] for i in range(n)]

        for i,j in pre:
            adj[j].append(i)

        indegree = [0]*n

        for i in range(n):
            for j in adj[i]:
                indegree[j] += 1

        q = deque()

        for i in range(n):
            if indegree[i] == 0:
                q.append(i)

        topo = [] 

        while q:
            node = q.popleft()
            topo.append(node)

            for i in adj[node]:
                indegree[i] -= 1
                if indegree[i] == 0:
                    q.append(i)
        return topo if len(topo) == n else []                              