class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        #hello this is a new comment
        # moving forward i will add space and time complexity for 
        # beggiiners to understand the code better
        seen = {}

        # 2,7,11,15
        # 2 index 0, enumerate
        # 7 index 1, enumerate
        for i, num in enumerate(nums):

            # 2,7,11,15
            # num = 2
            # comp = 9 - 7
            # 2 = 9 - 7
            # comp = 2
            comp = target - num
            
            #comp in seen
            #is 2 in seen
            # yes 2 in seen 
            if comp in seen:
                # return index of 2 and 7
                # 0,1
                return [seen[comp], i]
            
            # seen[2] = 0
            # {2:0}, i saw 2 at 0
            seen[num] = i
        
        return []