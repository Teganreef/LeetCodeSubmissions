class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1
        current_char = nums[0]
        for char in nums:
            if char != current_char:
                nums[k] = char
                k += 1
                current_char = char
        return k
