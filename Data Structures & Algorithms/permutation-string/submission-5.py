class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s2cnt = {}
        match = 0
        l = 0
        s1cnt = Counter(s1)
        for i in range(len(s1)):
            s2cnt[s2[i]] = 1 + s2cnt.get(s2[i],0)
        if s1cnt == s2cnt:
            return True
        for r in range(len(s1),len(s2)):
            s2cnt[s2[r]] = 1 + s2cnt.get(s2[r],0)
            s2cnt[s2[l]] -= 1
            if s2cnt[s2[l]] == 0:
                del s2cnt[s2[l]]
            if s1cnt == s2cnt:
                return True
            l += 1
        return False

        