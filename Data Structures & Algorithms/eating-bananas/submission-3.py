class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        # binary search on the ans
        # always go left, unless needed to go right
        # once all lefts exhausted and must go right, min has been found

       
        mid = 0
        down = False
        mink = r
        while l <= r:
            mid = (l + r) // 2
            timetaken = sum([math.ceil(i/mid) for i in piles])

            # mid is under the limit keep going down
            if timetaken <= h:
                r = mid - 1
                mink = mid
                down = True
            elif not down:
                l = mid + 1
                mink = mid
            else:
                return mink
        return mink



