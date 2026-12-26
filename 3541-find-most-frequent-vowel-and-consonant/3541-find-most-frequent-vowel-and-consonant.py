class Solution:
    def maxFreqSum(self, s: str) -> int:
        vowels = {}
        cons = {}
        for i in s:
            if i.isalpha():
                if i in "aeiou":
                    vowels[i] = vowels.get(i,0) + 1
                else:
                    cons[i] = cons.get(i,0) + 1
        v_max = max(vowels.values(),default = 0)
        c_max = max(cons.values(),default = 0)
        return v_max + c_max

        