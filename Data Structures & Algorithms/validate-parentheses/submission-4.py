class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid_pairs = {"}":"{", ")":"(", "]":"["}

        for c in s:
            if c in valid_pairs:
                if stack and stack[-1] == valid_pairs[c]:
                    stack.pop()
                else:
                    return False
            
            else:
                stack.append(c)

        return True if not stack else False