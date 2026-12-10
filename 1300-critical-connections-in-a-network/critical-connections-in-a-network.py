class Solution(object):
    def criticalConnections(self, n, connections):
        """
        :type n: int
        :type connections: List[List[int]]
        :rtype: List[List[int]]
        """
        bridges = []   
        self.timer = 1
        adj = [[] for i in range(n)]

        for u, v in connections:
            adj[u].append(v)
            adj[v].append(u)

        visited = [0]*n
        tin = [0]*n
        low = [0]*n
        bridgr = []    
        for i in range(n):
            if visited[i] == 0:
                self.dfs(i,-1,visited, adj, tin, low, bridges)
        return bridges

    def dfs(self, node, parent, visited, adj, tin, low, bridges):
        visited[node] = 1
        tin[node] = low[node] = self.timer
        self.timer += 1

        for i in adj[node]:
            if i == parent:
                continue
            if visited[i] == 0:
                self.dfs(i, node, visited, adj, tin, low, bridges)
                low[node] = min(low[node], low[i])

                if low[i] > tin[node]:
                    bridges.append((i, node))
            else:
                low[node] = min(low[node], tin[i])        