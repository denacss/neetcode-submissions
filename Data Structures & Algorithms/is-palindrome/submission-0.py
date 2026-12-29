class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        filtered = ""
        for c in s:
            if c.isalnum():
                filtered += c
        
        reverse = filtered[::-1]

        if reverse == filtered: return True
        return False
