class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        new_arr = []
        res_arr = []
        for point in points:
            dist = math.sqrt((point[0] ** 2) + (point[1] ** 2))
            new_arr.append([-dist, point[0], point[1]])
        
        heapq.heapify(new_arr)
        while len(new_arr) > k:
            heapq.heappop(new_arr)
        for dist, x, y in new_arr:
            res_arr.append([x, y])

        return res_arr