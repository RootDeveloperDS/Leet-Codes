class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        # [Capacity Bound] Total measurable water can never exceed both jugs combined
        if x + y < target :return False

        # [Bézout's Identity] Exact target is reachable iff it's divisible by gcd(x, y)
        # only that water can be measured if its divisible by the HCF of both numbers, since we can only measure the water capacity which is multiple of the HCF.
        if target % gcd(x,y)==0:
            return True

        # [Unreachable Remainder]
        return False
        