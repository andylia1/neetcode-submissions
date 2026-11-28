class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones)):
            stones[i] = -1 * stones[i]
        
        heapq.heapify(stones)
        
        while len(stones) > 1:
            max1 = heapq.heappop(stones)
            max2 = heapq.heappop(stones)
            to_add = abs(max2 - max1)
            if to_add != 0:
                heapq.heappush(stones, -1 * to_add)
        
        if stones:
            return -1 * stones[0]
        else:
            return 0