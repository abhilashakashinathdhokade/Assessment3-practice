a=[23,54,64,43,25,67,98]
a.sort()
key=int(input("tak kahi tari"))
low=0
high=len(a)-1
found=False

while low<=high:
    mid=(low+high)//2

    if a[mid]==key:
        found=True
        break
    elif a[mid]<key:
        low=mid+1

    else:
        high=mid-1     

if found:
    print("found")

else:
    print("not found")
