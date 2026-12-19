class Solution(object):
    def isPalindrome(self, x):
        las=str(x)
        
        fir=las[::-1]
        if las==fir:
            return True
        else:
            return False
        