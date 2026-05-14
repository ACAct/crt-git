'''
动态规划(Dynamic Programming,简称DP)是一种解决多阶段决策过程最优化问题的数学方法。

基本概念
定义：将复杂问题分解为相对简单的子问题，通过求解子问题并将结果存储起来避免重复计算
核心思想：记忆化搜索 + 最优子结构
动态规划的特点
1. 最优子结构
    问题的最优解包含子问题的最优解
    可以通过子问题的最优解推导出原问题的最优解
2. 重叠子问题
    在求解过程中，很多子问题会被多次重复计算
    通过存储已解决的子问题答案来避免重复计算
3. 无后效性
    某个阶段的状态一旦确定，不受这个状态的产生方式影响
    后面的决策不会改变前面已知的状态值
解题步骤
1.定义状态 - 明确dp数组的含义
2.确定状态转移方程 - 找到当前状态与之前状态的关系
3.初始化边界条件 - 设置初始值
4.确定计算顺序 - 按照依赖关系依次计算
5.返回最终结果
'''

class Solution:
    def rob(self, nums: list[int]) -> int:
        """
        打家劫舍问题：计算在不触发相邻房屋报警系统的情况下能偷到的最大金额
            
        Args:
            nums (list[int]): 表示每间房屋中金钱数量的列表,nums[i]表示第i间房屋的金额
                
        Returns:
            int: 能够偷到的最大金额
        """
        n=len(nums)
        if n==1:
            return nums[0]
        elif n==2:
            return max(nums[1],nums[0])
            
        # 初始化动态规划数组，dp[i]表示偷到第i间房屋时能获得的最大金额
        dp=[0]*n
        dp[0]=nums[0]
        dp[1]=max(nums[0],nums[1])
            
        # 动态规划递推：对于第i间房屋，可以选择偷或不偷
        # 偷：dp[i-2]+nums[i]（偷当前房屋+之前最大金额）
        # 不偷：dp[i-1]（不偷当前房屋，保持之前最大金额）
        for i in range(2,n):
            dp[i]=max(dp[i-1],dp[i-2]+nums[i])
        return dp[n-1]

    def deleteAndEarn(self, nums: list[int]) -> int:
            """
            每次操作中，选择任意一个 nums[i] ，删除它并获得 nums[i] 的点数。
            之后，你必须删除 所有 等于 nums[i] - 1 和 nums[i] + 1 的元素。
            使用动态规划解决该问题，类似于打家劫舍问题
            Args:
                nums (list[int]): 表示整数数组
            Returns:
                int: 你能通过这些操作获得的最大点数。
            """
            if not nums:
                return 0
            from collections import Counter
            # 统计每个数字出现的次数
            count = Counter(nums)
            n = max(nums)
            # sums[i] 表示数字i的总点数（数字i的值乘以其出现次数）
            sums = [0] * (n + 1)
            for num in count:
                sums[num] = count[num] * num
            # dp[i] 表示考虑数字0到i时能获得的最大点数
            dp = [0] * (n + 1)
            for i in range(n + 1):
                if i == 0:
                    dp[i] = 0
                elif i == 1:
                    dp[i] = sums[i]
                else:
                    # 对于数字i，有两种选择：
                    # 1. 不选数字i，则最大点数为dp[i-1]
                    # 2. 选数字i，则不能选数字i-1，最大点数为dp[i-2] + sums[i]
                    dp[i] = max(dp[i - 1], dp[i - 2] + sums[i])
            return dp[n]

    def uniquePaths(self, m: int, n: int) -> int:
            """
            计算从网格左上角到右下角的不同路径数量
            
            Args:
                m (int): 网格的行数
                n (int): 网格的列数
                
            Returns:
                int: 从左上角到右下角的不同路径总数
            """
            if not m or not n:
                return 0
            # 初始化动态规划表，dp[i][j]表示到达位置(i,j)的路径数量
            dp = [[0] * n for _ in range(m)]
            for i in range(m):
                for j in range(n):
                    if i == 0 and j == 0:
                        dp[i][j] = 1
                    elif i == 0:
                        dp[i][j] = dp[i][j - 1]
                    elif j == 0:
                        dp[i][j] = dp[i - 1][j]
                    else:
                        # 当前位置的路径数等于上方和左方位置路径数之和
                        dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
            return dp[-1][-1]

    def minPathSum(self, grid: list[list[int]]) -> int:
        """
        计算从网格左上角到右下角的最小路径和
            
        参数:
            grid (list[list[int]]): 二维网格，包含非负整数
                
        返回值:
            int: 从左上角到右下角的最小路径和
        """
        m=len(grid)
        n=len(grid[0])
        if not m or not n:
            return 0
        # 初始化动态规划表
        dp=[[0]*n for _ in range(m)]
        dp[0][0]=grid[0][0]
        # 填充第一列
        for i in range(1,m):
            dp[i][0]=dp[i-1][0]+grid[i][0]
        # 填充第一行并计算其余位置的最小路径和
        for j in range(1,n):
            dp[0][j]=dp[0][j-1]+grid[0][j]
            for i in range(1,m):
                dp[i][j]=min(dp[i-1][j],dp[i][j-1])+grid[i][j]
        return dp[-1][-1]

    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        """
        给定一个包含非负整数的 m x n 网格 grid ，请找出一条从左上角到右下角的路径，使得路径上的数字总和为最小。
        网格中的障碍物和空位置分别用 1 和 0 来表示。机器人的移动路径中不能包含任何有障碍物的方格。
        说明：每次只能向下或者向右移动一步。
        Args:
            obstacleGrid (list[list[int]]): 包含非负整数的二维网格
        
        Returns:
            int: 最小路径和
        """
        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        if not m or not n or obstacleGrid[0][0]==1 or obstacleGrid[-1][-1]==1: 
            return 0
        # 创建动态规划数组，dp[i][j]表示从左上角到(i,j)的最小路径和
        dp=[[0]*n for _ in range(m)]
        dp[0][0]=1
        for i in range(1,m):
            if obstacleGrid[i][0]==1:
                break
            dp[i][0]=1
        for j in range(1,n):
            if obstacleGrid[0][j]==1:
                break
            dp[0][j]=1
        for i in range(1,m):
            for j in range(1,n):
                if obstacleGrid[i][j]==1:
                    continue
                if i>0:
                    dp[i][j]+=dp[i-1][j]
                if j>0:
                    dp[i][j]+=dp[i][j-1]
        return dp[-1][-1]

    def minimumTotal(self, triangle: list[list[int]]) -> int:
        """
        给定一个三角形 triangle ，找出自顶向下的最小路径和。
        每一步只能移动到下一行中相邻的结点上。相邻的结点 在这里指的是 下标 与 上一层结点下标 相同或者等于 上一层结点下标 + 1 的两个结点。也就是说，如果正位于当前行的下标 i ，那么下一步可以移动到下一行的下标 i 或 i + 1 。
        Args:
            triangle (list[list[int]]): 三角形
        
        Returns:
            int: 最小路径和
        """
        m=len(triangle)
        n=len(triangle[-1])
        if not m or not n:
            return 0
        if m==1:
            return triangle[0][0]
        # 创建动态规划数组，dp[i][j]表示从左上角到(i,j)的最小路径和
        if m==2:
            return min(triangle[0][0]+triangle[1][0],triangle[0][0]+triangle[1][1])
        dp=[[0]*n for _ in range(m)]
        dp[0][0]=triangle[0][0]
        for i in range(1,m):
            dp[i][0]=dp[i-1][0]+triangle[i][0]
        k=2
        for i in range(1,m):
            for j in range(1,k):
                dp[i][j]=min(dp[i-1][j],dp[i-1][j-1])+triangle[i][j]
            k+=1
        return min(dp[-1])
    
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        if not n:
            return 0
        if n==1:
            return matrix[0][0]
        dp=[[0]*n for _ in range(n)]
        for i in range(0,n):
            dp[0][i]=matrix[0][i]
        for i in range(1,n):
            for j in range(0,n):
                if j==0:
                    dp[i][j]=min(dp[i-1][j],dp[i-1][j+1])+matrix[i][j]
                elif j==n-1:
                    dp[i][j]=min(dp[i-1][j-1],dp[i-1][j])+matrix[i][j]
                else:
                    dp[i][j]=min(dp[i-1][j-1],dp[i-1][j],dp[i-1][j+1])+matrix[i][j]
        return min(dp[-1])
    

    def maximalSquare(self, matrix: list[list[str]]) -> int:
        """
        给定一个二进制矩阵，找到只包含 1 的最大正方形，并返回其面积。
        Args:
            matrix (list[list[str]]): 二进制矩阵
        
        Returns:
            int: 最大正方形的面积
        """
        m=len(matrix)
        n=len(matrix[0])
        if not m or not n:
            return 0
        flag=False
        # 创建动态规划数组，dp[i][j]表示以(i,j)为右下角的最大正方形的边长
        dp=[[0]*n for _ in range(m)]
        for i in range(0,m):
            if matrix[i][0]=='1':
                flag=True
                dp[i][0]=1
        for j in range(0,n):
            if matrix[0][j]=='1':
                flag=True
                dp[0][j]=1
        max_side=0
        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j]=='1':
                    dp[i][j]=min(dp[i-1][j-1],dp[i-1][j],dp[i][j-1])+1
                    max_side=max(max_side,dp[i][j])
                else:
                    dp[i][j]=0
        if any(row for row in dp) and max_side==0:
            return 1
        return max_side**2


if __name__ == "__main__":
    s=Solution()
    print("打家劫舍：",end="")
    print(s.rob([1,2,3,1]))
    print("最小路径和：",end="")
    print(s.minPathSum([[1,2,3],[4,5,6]]))
    print("不同路径：",end="")
    print(s.uniquePaths(3,7))
    print("删除并获得点数：",end="")
    print(s.deleteAndEarn([2,2,3,3,3,4]))
    print("不同路径：",end="")
    print(s.uniquePathsWithObstacles([[0,0,0],[0,1,0],[0,0,0]]))
    print("最小下降路径和：",end="")
    print(s.minFallingPathSum([[2,1,3],[6,5,4],[7,8,9]]))
    print("最小路径和：",end="")
    print(s.minimumTotal([[2],[3,4],[6,5,7],[4,1,8,3]]))
    print("最大正方形面积：",end="")
    print(s.maximalSquare([["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]))
    print("最大正方形面积：",end="")
    print(s.maximalSquare([["0","1"],["1","0"]]))