class Solution:
    def replaceDigits(self, s: str) -> str:
        '''# for understanding
        # METHOD 0

        # creating its list to be mutable [Since String are immutable].
        s_list= list(s)

        def shift(ch:str ,offset:int):# our function , we can also do directly , and can remove the nested function overhead too.
            return chr(ord(ch)+offset)

        for i in range(1,len(s),2): # loop every oddn num, and replace digit , with its suitable character.
            s_list[i] = shift(s[i-1], int(s[i]))

        return "".join(s_list)
        '''
        ###############
        """
        # optmising it.
        # METHOD 1

        # creating its list to be mutable [Since String are immutable].
        s_list= list(s)

        for i in range(1,len(s),2): # loop every oddn num, and replace digit , with its suitable character.
            s_list[i] = chr(ord(s[i-1])+int(s[i]))

        return "".join(s_list)
        """
        ################
        # optmising it.
        # METHOD 2

        return "".join(
            chr(ord(s[i-1])+int(s[i])) if i%2 else CH
            for i,CH in enumerate(s)
        )
