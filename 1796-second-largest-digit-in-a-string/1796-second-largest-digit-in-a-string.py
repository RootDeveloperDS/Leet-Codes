class Solution:
    def secondHighest(self, s: str) -> int:
        sec_max = -1
        maxx = -1

        for char in s:
            if char.isdigit():
                num = int(char)
                if num > maxx:
                    sec_max = maxx
                    maxx = num
                elif sec_max < num < maxx:# if greater than the sec_max, but small then max
                    sec_max = num


        return sec_max