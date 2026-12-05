class Solution:
    def printVertically(self, s: str) -> List[str]:
        words = s.split()
        ans=[]
        max_word_length = max(len(word) for word in words)

        for col in range(max_word_length):
            column_chars = []
            for word in words:
                # add a space if this word ends before the current column
                char = word[col] if len(word)>col else " "
                column_chars.append(char)
            
            # Combine characters and trim trailing spaces (keeping leading/middle ones)
            ans.append("".join(column_chars).rstrip())


        return ans


