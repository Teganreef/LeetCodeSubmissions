class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        counter = 0
        canidate = 0
        for number in nums:
            if counter == 0:
                canidate = number
            if number == canidate:
                counter += 1
            else: 
                counter -= 1 
        return canidate


