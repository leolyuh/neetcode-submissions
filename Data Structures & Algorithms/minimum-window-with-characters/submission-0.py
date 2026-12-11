class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not s or not t or len(s) < len(t):
            return ""

        tCount, window = {}, {}
        for c in t:
            tCount[c] = 1 + tCount.get(c, 0)

        have, need = 0, len(tCount)
        res, resLen = [-1, -1], float("inf")

        l = 0
        for r in range(len(s)):
            # 1. Expand right pointer until (or while) window is valid
            c = s[r]
            window[c] = 1 + window.get(c, 0)
            if c in tCount and window[c] == tCount[c]:
                have += 1

            # 2. Once valid, record length and shrink from left as far as valid
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                left_char = s[l]
                window[left_char] -= 1
                if left_char in tCount and window[left_char] < tCount[left_char]:
                    have -= 1
                l += 1

        # 3. Return shortest valid substring found (or "" if none)
        left_idx, right_idx = res
        return s[left_idx : right_idx + 1] if resLen != float("inf") else ""