class Solution(object):
    def lengthOfLongestSubstring(self, s):
        max_len = 0

        for i in range(len(s)):
            res = []
            for next in s[i:]:
                if next in res:
                    break
                res.append(next)
            max_len = max(max_len, len(res))

        return max_len
