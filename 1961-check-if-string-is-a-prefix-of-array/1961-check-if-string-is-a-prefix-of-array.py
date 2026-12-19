class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        for word in words:
            prefix += word # create the prefix
            if s == prefix: # if s == prefix => True
                return True
            if len(prefix) > len(s): # if length(prefix) > len(s), then False 
                return False

        return False


