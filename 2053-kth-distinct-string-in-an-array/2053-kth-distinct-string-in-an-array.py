class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        result = {}
        list_ = []
        for i in arr:
            result[i] = result.get(i,0) + 1
        for i in arr:
            if result [i] == 1:
                list_.append(i)
        if len(list_) >= k:
            return list_[k - 1]
        else:
            return ""

        