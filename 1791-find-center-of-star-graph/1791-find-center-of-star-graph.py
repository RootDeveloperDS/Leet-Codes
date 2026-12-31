class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # return the vertex, that is common on the 2 elements
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]