class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        result = ""
        for i in s:
            if not ('a' <= i <= 'z'):
                n = int(i)
                next_ = chr((ord(result[-1]) + n ))
                result += next_
            else:
                result += i
        return result
