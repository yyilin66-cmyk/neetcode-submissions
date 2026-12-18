class Solution:
    def minWindow(self, s: str, t: str) -> str:
        l,r = 0,0
        need = Counter(t)
        window = defaultdict(int)
        minlength = float("inf")
        matches = 0
        req = len(need)
        resl,resr = 0,0

        for r, c in enumerate(s):
            if c in need:
                window[c] += 1
                if window[c] == need[c]:
                    matches += 1
            while matches == req:
                if r-l + 1 < minlength:
                    minlength = r-l+1
                    resl,resr = l,r
                if s[l] in need:
                    window[s[l]] -= 1
                    if window[s[l]] < need[s[l]]:
                        matches -=1
                l += 1

        return s[resl:resr+1] if minlength != float("inf") else ""
                    

        