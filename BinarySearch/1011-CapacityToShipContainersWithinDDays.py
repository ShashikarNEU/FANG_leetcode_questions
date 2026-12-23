# MED HARD PROBLEM
# nlogS, 1
class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        # start, we need to maximize days, think. we take max(weights) and find the largest day
        # end, we need to mimnize days so, take sum(weights)
        start = max(weights)
        end = sum(weights)
        result = end
        # we put the result to be max capacity and we minize it to find our answer

        while start <= end:
            middle = (start+end)//2

            k_days = 1
            load = 0
            for weight in weights:
                if load + weight > middle:
                    k_days += 1
                    load = 0
                
                load += weight


            if k_days <= days:
                end = middle - 1
                result = middle
            elif k_days > days:
                start = middle + 1
        
        return result