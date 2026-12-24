class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def calc(rate):
            time = 0
            for pile in piles:
                time += math.ceil(pile/rate)
            return time
        top = max(piles)
        start = 1
        res = float('infinity')

        while start <= top:
            mid = (start + top) // 2
            time = calc(mid)
            if time <= h:
                res = min(res, mid)
                top = mid - 1
            else:
                start = mid + 1


        return res
