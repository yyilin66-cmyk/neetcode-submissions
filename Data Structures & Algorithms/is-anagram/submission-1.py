class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        cnt = {}
        for c in s:
            cnt[c] = 1 + cnt.get(c,0)
        for c in t:
            cnt[c] = cnt.get(c,0) - 1
        for c in cnt:
            if cnt[c] != 0:
                return False
        return True
