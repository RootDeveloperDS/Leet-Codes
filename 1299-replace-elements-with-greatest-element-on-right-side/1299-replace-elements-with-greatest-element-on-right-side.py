class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        right_max = -1


        for i in range(len(arr)-1, -1, -1):# back from right to left
        # find the right maxf rom previous max and current number
            new_max= max(right_max, arr[i])
            # set the surrent index with the right max
            arr[i] = right_max
            # update the right_max value for next turn
            right_max = new_max

        return arr