class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = ""
        for i in s:
            if i.isalnum():
                a += i
        left =0
        right = len(a)-1
        while left < right:
            if a[left].lower() != a[right].lower():
                return False
            left += 1
            right -= 1
        return True
        