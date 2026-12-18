class Solution:
    def maximum69Number(self, num: int) -> int:
        max_pv = 0
        temp = num
        curr_pv = 1
        while temp: # while number exist.
            last_d = temp % 10 #last digit
            temp = temp // 10 # reduce temp / 10
            if last_d < 9:
                max_pv = curr_pv
            
            curr_pv = curr_pv * 10 # pv *10
        
        return num + (3 * max_pv) # multiplying 3 , to make the 6 + 3 -> 9

