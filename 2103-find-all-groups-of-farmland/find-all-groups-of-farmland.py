class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m,n=len(land),len(land[0])
        visited=set()
        def bfs(i,j):
            row,col=i,j
            q=deque([(i,j)])
            while q:
                r,c=q.popleft()
                for nr,nc in [(r+1,c),(r,c+1),(r-1,c),(r,c-1)]:
                    if 0<=nr<m and 0<=nc<n and land[nr][nc]==1 and ((nr,nc) not in visited):
                        visited.add((nr,nc))
                        row=max(nr,row)
                        col=max(nc,col)
                        q.append((nr,nc))
            return (row,col)

        res=[]
        for i in range(m):
            for j in range(n):
                if (i,j) not in visited and land[i][j]==1:
                    print(i,j)
                    visited.add((i,j))
                    i1,j1=bfs(i,j)
                    res.append([i,j,i1,j1])
        return res
                