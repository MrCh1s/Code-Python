import sys
data = sys.stdin.read().splitlines()
i = 0
stack = set()
while (data[i] != '*'):
    stack.add(data[i])
    i += 1
i += 1
while (data[i] != '***'):
    cmd, ob = data[i].split()
    if cmd == 'find':
        print(1 if ob in stack else 0)
    elif cmd == 'insert':
        if ob not in stack:
            print(1)
        else:
            print(0)
    i += 1