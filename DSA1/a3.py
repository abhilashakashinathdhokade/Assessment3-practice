#Binary Search

#Binary Search searches for an element by repeatedly dividing a sorted list into two halves.
count=0
a=[]
n=int(input("enter no. elements"))

a=list(map(int,input("enter elements in ascending with spaces").split()))

while len(a) !=n:
    print("print exactly",n,"elements")

key=int(input("enter element to search"))   
found=False

low=0
high=len(a)-1

found=False

while low<=high:
    mid=(low+high)//2


    if a[mid] == key:
        found=True
        break
    
    elif key>a[mid]:
        low=mid+1

    else:
        high=mid-1

if found:
    print("element fount")
else:
    print("element not found")                
    

