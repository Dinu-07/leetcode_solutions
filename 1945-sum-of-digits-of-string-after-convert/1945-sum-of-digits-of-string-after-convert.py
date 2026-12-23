class Solution:
    def getLucky(self, s: str, k: int) -> int:
        list_ = []
        
        for i in s:
                result = ord(i) - 96
                list_.append(str(result))
        ans = int("".join(list_))
    
        i = 1
        
        while (i<=k):
            num = 0
            while(ans > 0):
                r = ans % 10
                num += r
                ans //= 10
            ans = num
            i+=1
            
        return ans
    
        

            



        