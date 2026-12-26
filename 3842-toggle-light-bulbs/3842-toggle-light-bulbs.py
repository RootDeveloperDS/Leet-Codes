class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs_state = [False] * 101
        for b in bulbs:
            bulbs_state[b] = not bulbs_state[b]  # flip condition.

        return [i for i, state in enumerate(bulbs_state) if state]  # if state is true(on)
