"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None
        hmp = {}
        q = deque()
        q.append(node)
        hmp[node] = Node(node.val)
        while q:
            curr = q.popleft()
            for n in curr.neighbors:
                if n not in hmp:
                    hmp[n] = Node(n.val)
                    q.append(n)
                hmp[curr].neighbors.append(hmp[n])
        
        return hmp[node]
        