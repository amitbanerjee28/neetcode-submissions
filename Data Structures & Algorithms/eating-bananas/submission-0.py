class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if not piles:
            raise ValueError("Empty piles")
        if h <len(piles):
            raise ValueError("piles length short")
        def hours(k:int):
            return sum(-(-p//k) for p in piles)
        lo,hi= 1,max(piles)
        while lo < hi:
            mid = lo + (hi-lo)//2
            if hours(mid) <= h:
                hi = mid
            else:
                lo = mid+1
        return lo