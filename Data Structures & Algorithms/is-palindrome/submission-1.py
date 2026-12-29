class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        filtered = ""
        for c in s:
            if c.isalnum():
                filtered += c

        j = len(filtered) - 1
        for i in range(j):
            if filtered[i] != filtered[j]: return False
            j -= 1

        return True

      
 
