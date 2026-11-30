class Solution:
    def climbStairs(self, n: int) -> int:
        # n = number of steps 
        prev = [0] * n
        for i in range(n):
            if i > 1:
                prev[i] = prev[i-2] + prev[i-1]
            elif i == 1:
                prev[i] = 2
            else:
                prev[i] = 1


        return prev[-1]