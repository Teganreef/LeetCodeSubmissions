class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_setence = ""
        for char in s:
            if char.isalnum():
                new_setence += char.lower()
        if new_setence == new_setence[::-1]:
            return True
        return False

        