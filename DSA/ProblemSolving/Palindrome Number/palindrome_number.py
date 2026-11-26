class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x != 0 and x % 10 == 0):
            return False
        rev = 0

        while rev < x:
            last_digit = x % 10
            rev = rev * 10 + last_digit 
            x = x // 10

        return x == rev or x == rev // 10
    
    def isPalindromebySlicing(self, x: int) -> bool:
        return str(x) == str(x)[::-1]

ans = Solution()
print(ans.isPalindrome(x=1221))
print(ans.isPalindromebySlicing(x=1221))