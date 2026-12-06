class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        seen_dict = {}
        for num in nums:
            if num in seen_dict:
                seen_dict[num] += 1 
            elif num not in seen_dict:
                seen_dict[num] = 1
        return max(seen_dict, key=seen_dict.get)
