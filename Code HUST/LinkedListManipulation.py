#Linked List Manipulation
def main():
    import sys
    data = sys.stdin.read().strip().split()
    n = int(data[0])
    arr = list(map(int, data[1 : n + 1]))
    commands = data[1+n:]

    i = 0
    while i < len(commands):
        cmd = commands[i]
        if cmd == '#':
            break
        elif cmd == 'addlast':
            k = int(commands[i+1])
            if k not in arr:
                arr.append(k)
            i += 2
        elif cmd == 'addfirst':
            k = int(commands[i+1])
            if k not in arr:
                arr.insert(0, k)
            i += 2
        elif cmd == 'addafter':
            u, v = int(commands[i + 1]), int(commands[i + 2])
            if v in arr and u not in arr:
                idx = arr.index(v)
                arr.insert(idx + 1, u)
            i += 3
        elif cmd == 'addbefore':
            u, v = int(commands[i + 1]), int(commands[i + 2])
            if v in arr and u not in arr:
                idx = arr.index(v)
                arr.insert(idx, u)
            i += 3
        elif cmd == 'remove':
            k = int(commands[i+1])
            if k in arr:
                arr.remove(k)
            i += 2
        elif cmd == 'reverse':
            arr.reverse()
            i += 1
        else:
            i += 1

    print(" ".join(map(str, arr)))

if __name__ == "__main__":
    main()


