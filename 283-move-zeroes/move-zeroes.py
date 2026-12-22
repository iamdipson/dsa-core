class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        # adding all the non 0 to the left instead
        l = 0
        # go through the nums list
        for right in range(len(nums)):
            # if nums[i] is not zero
            if nums[right]:

                # 0,1,0,3,12
                # swap 0 and 1
                # 1,0,0,3,12
                nums[l], nums[right] = nums[right], nums[l]
                l += 1
            
        return nums