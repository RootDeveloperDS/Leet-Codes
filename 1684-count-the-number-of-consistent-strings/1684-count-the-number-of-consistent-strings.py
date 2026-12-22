class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        # assme all the strings are consistent
        count = len(words)
        allowed = set(allowed) # to reduce the runtime

        # now verify that what all are consistent and update count
        for word in words:  # for every word
            for ch in word:  # for char of words
                if ch not in allowed:  # if any character in word is banned, decrement the count.
                    count -= 1
                    break

        return count


# T(N) = O(n + m)
# S(N) = O(1)