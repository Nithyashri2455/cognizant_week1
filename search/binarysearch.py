a=list(map(int,input().split()))
x=int(input())
l=0
r=len(a)-1
while l <= r:
    mid=(l+r)//2
    if a[mid]==x:
        print("Element found at index:",mid)
        break
    elif a[mid]<x:
        l=mid+1
    else:
        r=mid-1
else:
    print("Element not found")
    