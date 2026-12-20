class Solution:
    def dfs(self,node,adj,visited,inpath):

        if node in inpath:
            return False

        if node in visited:
            return True
        visited.add(node)
        inpath.add(node)
        for neigbor in adj[node]:
            if self.dfs(neigbor,adj,visited,inpath) is False:
                return False

        inpath.remove(node)
        return True

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}
        visited = set()
        inpath = set()
        for i in range(numCourses):
            adj[i] = []
        
        for course,preq in prerequisites:
            adj[preq].append(course)
        
        for node in range(numCourses):
            if node in visited:
                continue
            
            if self.dfs(node,adj,visited,inpath) is False:
                return False

        return True

    