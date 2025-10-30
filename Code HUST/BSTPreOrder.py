class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key) 
    return root
def preorder(root, result):
    if root:
        result.append(root.key)
        preorder(root.left, result)
        preorder(root.right, result)
def main():
    root = None
    while True:
        line = input().strip()
        if line == '#':
            break
        cmd, val = line.split()
        if cmd == 'insert':
            root = insert(root, int(val))
    
    result = []
    preorder(root, result)
    print(" ".join(map(str, result)))

if __name__ == "__main__":
    main()


