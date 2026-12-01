class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        prev = [0] * (len(cost))
        prev[0] = cost[0]
        prev[1] = cost[1]

        for i in range(2, len(cost)):
            prev[i] = min(prev[i - 1], prev[i - 2]) + cost[i]

        return min(prev[-1], prev[-2])