

class Solution:
    def findPath(self, a):
        m = len(a)
        n = len(a[0])

        if a[0][0] == 0 or a[m-1][n-1] == 0:
            return ""

        visited = [[0 for j in range(n)] for i in range(m)]

        def move(i, j, path):

            if i == m-1 and j == n-1:
                return path

            visited[i][j] = 1

            # Top
            if i-1 >= 0 and a[i-1][j] == 1 and visited[i-1][j] == 0:
                ans = move(i-1, j, path+"T")
                if ans != "":
                    return ans

            # Down
            if i+1 < m and a[i+1][j] == 1 and visited[i+1][j] == 0:
                ans = move(i+1, j, path+"D")
                if ans != "":
                    return ans

            # Left
            if j-1 >= 0 and a[i][j-1] == 1 and visited[i][j-1] == 0:
                ans = move(i, j-1, path+"L")
                if ans != "":
                    return ans

            # Right
            if j+1 < n and a[i][j+1] == 1 and visited[i][j+1] == 0:
                ans = move(i, j+1, path+"R")
                if ans != "":
                    return ans

            visited[i][j] = 0
            return ""

        return move(0, 0, "")


a = [[1,1,0,0],
     [1,1,1,1],
     [0,0,0,1],
     [1,1,1,1]]

s = Solution()
print(s.findPath(a))
