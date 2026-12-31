class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # return the vertex, that is common on the 2 elements
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
        # mathematically we can do & ops on the first 2 elements as set(), and return the element
        # return (set(edges[0]) & set(edges[1])).pop()