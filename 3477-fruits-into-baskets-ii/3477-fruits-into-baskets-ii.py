class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        fruits_remain = len(fruits)
        for i in range(len(fruits)):
            for j in range(len(baskets)):
                # if fruit can be placed, so fill that basket, and break the basket searching.
                if fruits[i] <= baskets[j]:
                    baskets[j] = 0  # denoting fruit placed and basket full.
                    fruits_remain -= 1
                    break  # break the basket search and go for next fruit.

        return fruits_remain

# T(N) = O(N^2)
# S(N) = O(1)