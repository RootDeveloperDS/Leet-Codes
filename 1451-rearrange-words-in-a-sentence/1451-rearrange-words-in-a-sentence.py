class Solution:
    def arrangeWords(self, text: str) -> str:
        words = sorted(
            text.split(), key=len
        )  # key=len : Tells sorted() what to measure when comparing two items.
        # print(words)
        return " ".join(
            words
        ).capitalize()  # joins each words, by space, and the capatalise() function only capatilise the 0 index of the full string and makes all other lowercase
