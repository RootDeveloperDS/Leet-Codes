class Solution:
    def nthPersonGetsNthSeat(self, n: int) -> float:
        return 1.0 if n==1 else 0.5 
        # if only 1 person, then seat must be its own, or else, we have always 50% chance of getting seat.
        