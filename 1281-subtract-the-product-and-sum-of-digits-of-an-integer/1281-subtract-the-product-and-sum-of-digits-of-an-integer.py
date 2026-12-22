class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        add = 0
        num = n
        while(n>0):
            r = n % 10
            n //= 10
            product *= r
            add += r
        return product - add
        