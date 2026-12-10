class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        low = 1 # one banana per hour
        high = max(piles) # all bananas each pile

        while low < high:
            mid = (low + high) // 2

            if self.totalTime(mid, piles) > h:
                low = mid + 1
            elif self.totalTime(mid, piles) <= h:
                high = mid
        return high

    def totalTime(self, bananasPerHour, piles):
        time = 0
        for x in piles:
            time += math.ceil(x / bananasPerHour)
        return time
        





        
        




        


        