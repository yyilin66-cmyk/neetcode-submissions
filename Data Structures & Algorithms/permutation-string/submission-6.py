from collections import Counter, defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        need = Counter(s1)           # s1 每个字母要几个
        window = defaultdict(int)    # 窗口里每个字母有几个
        matches = 0                  # 有几种字母的数量已经对上了

        for r, c in enumerate(s2):
            # 右边进来
            if c in need:
                window[c] += 1
                if window[c] == need[c]:
                    matches += 1
                elif window[c] == need[c] + 1:
                    matches -= 1

            # 窗口超过 k，左边出去
            if r >= k:
                out = s2[r - k]
                if out in need:
                    window[out] -= 1
                    if window[out] == need[out]:
                        matches += 1
                    elif window[out] == need[out] - 1:
                        matches -= 1

            if matches == len(need):   # s1 里每种字母都对上了
                return True
        return False