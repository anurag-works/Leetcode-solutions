class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]

        return edges[0][1]
        



''' 1. A star graph is an undirected graph in which one central node is connected to all other nodes.

2. The center node is connected to every other node in the graph.

3. Every outer node is connected only to the center node.

4. There are no direct connections between the outer nodes.

5. A star graph with N nodes always contains exactly N-1 edges.

6. The degree of the center node is N-1.

7. The degree of every outer node is 1.

8. Every edge contains the center node.

9. The center node can be identified by comparing any two edges because they share exactly one common node.

10. A star graph is always connected and has no cycles. '''