class Solution:
    def reverseVowels(self, s: str) -> str:
        s = list(s)
        vowels = set("aeiouAEIOU")
        low,high = 0, len(s) - 1

        while low < high:
            while low < high  and s[low] not in vowels:
                low += 1
            while low < high  and s[high] not in vowels:
                high -= 1
            if low < high:
                # swap them
                s[low], s[high] =  s[high], s[low]
                low += 1 
                high -= 1

        return "".join(s)

# T(N) = O(N)
# S(N) = O(N)