arr=list(map(int,input().split()))
x=int(input())
found=False
for i in range(len(arr)):
    if arr[i]==x:
        found=True
        break
if found:
    print("Element found at index",i)
else:
    print("Element not found")