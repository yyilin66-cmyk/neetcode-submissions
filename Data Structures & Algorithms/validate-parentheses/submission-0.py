class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashmap = {}
        hashmap["]"] = "["
        hashmap[")"] = "("
        hashmap["}"] = "{"
        for c in s:
            if c in hashmap:
                if not stack or stack[-1]!=hashmap[c]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(c)
        return True if not stack else False

        