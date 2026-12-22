class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # Method 1
        """
        ans = []
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):  # if index exist , add it for word1
                ans.append(word1[i])
            if i < len(word2):  # if index exist , add it for word2
                ans.append(word2[i])

        return "".join(ans)
        """

        # Method 2
        ans = []
        n = min(len(word1), len(word2))

        for i in range(n):  # append them untill the equal length,
            ans.append(word1[i])
            ans.append(word2[i])

        # append whatever is left from the longer string (one of these is empty "" )
        return "".join(ans) + word1[n:] + word2[n:]
