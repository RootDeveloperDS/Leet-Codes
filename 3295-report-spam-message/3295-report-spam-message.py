class Solution:
    def reportSpam(self, message: List[str], bannedWords: List[str]) -> bool:
        banned=set(bannedWords)
        count=0
        for word in message:# take every word
            if word in banned:# check tha the message word is banned or not , in set with O(1)look up
                count+=1
                if count>1:
                    return True

        return False

# complexity = O(m + n)