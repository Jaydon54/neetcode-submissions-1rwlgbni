class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_set: set = set(nums)
        return len(nums) != len(my_set)