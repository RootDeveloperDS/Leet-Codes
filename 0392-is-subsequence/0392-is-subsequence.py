class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if not s:
            return True

        s_index = 0
        for char in t:
            # if the char is equal.
            if char == s[s_index]:
                s_index += 1 # move to next S index.
                # if we found every character of the S.
                if s_index == len(s):
                    return True

        return False


