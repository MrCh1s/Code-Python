n = int(input())
arr = list(map(int, input().strip().split()))
b = False
for i in range (1, n):
    left = arr[:i]
    right = arr[i:]
    if sum(left) == sum(right):
        b = True
        print(i)
        break
if not b:
    print(0)





