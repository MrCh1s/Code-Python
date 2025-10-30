class Node:
    def __init__(self, id):
        self.id = id
        self.children = []

tree = {}
root = None

def preorder(u, res):
    if u is None:
        return
    res.append(u.id)
    for child in u.children:
        preorder(child, res)

def inorder(u, res):
    if u is None:
        return
    n = len(u.children)
    mid = n // 2
    for i in range(mid):
        inorder(u.children[i], res)
    res.append(u.id)
    for i in range(mid, n):
        inorder(u.children[i], res)

def postorder(u, res):
    if u is None:
        return
    for child in u.children:
        postorder(child, res)
    res.append(u.id)


import sys
for line in sys.stdin:
    line = line.strip()
    if line == '*':
        break
    parts = line.split()
    cmd = parts[0]
    if cmd == 'MakeRoot':
        u = int(parts[1])
        if u not in tree:
            tree[u] = Node(u)
        root = tree[u]
    elif cmd == 'Insert':
        u = int(parts[1])
        v = int(parts[2])
        if u not in tree and v in tree:
            tree[u] = Node(u)
            tree[v].children.append(tree[u])
    elif cmd == 'PreOrder':
        res = []
        preorder(root, res)
        print(*res)
    elif cmd == 'InOrder':
        res = []
        inorder(root, res)
        print(*res)
    elif cmd == 'PostOrder':
        res = []
        postorder(root, res)
        print(*res)
