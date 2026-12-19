class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        result = 0
        num = x
        while( x > 0 ):
            r = x % 10
            result += r
            x //= 10
        if num % result == 0:
            return result
        return -1
        