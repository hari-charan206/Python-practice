class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        Exists=any(x==target for x in nums)
        if Exists==True:
            return(nums.index(target))
        else:
            nums.append(target)
            nums.sort()
            return(nums.index(target))

#Given a sorted array of nums consisting of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.
