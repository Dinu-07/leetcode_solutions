class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        prefix = ""
        for i in words:
            prefix += i
            if prefix == s:
                return True
        return False  