class Solution:
    def rotateArrayByOne(self, nums):
        nums[:]=nums[1:]+nums[:1]
        return nums

#Given an integer array nums, rotate the array to the left by one.
