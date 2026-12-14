"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        adj = {}
        nodes = {}

        if node is None:
            return None

        def dfs(n):
            if not n or n.val in adj:
                return
            if n not in adj:
                adj[n.val] = []
            for neigh in n.neighbors:
                adj[n.val].append(neigh.val)
                if neigh.val not in nodes:
                    nodes[neigh.val] = Node(neigh.val)
                nodes[n.val].neighbors.append(nodes[neigh.val])
                dfs(neigh)
        
        head = Node(node.val)
        nodes[head.val] = head
        dfs(node)
        
        return head
