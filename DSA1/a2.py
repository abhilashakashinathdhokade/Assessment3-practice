count=0
a=[]
n=int(input("enter no.elements"))

a=list(map(int,input("enter elements with spaces").split()))

# for i in range(n):
#     num = int(input("Enter element: "))
#     a.append(num)

while len(a) !=n:
    print("enter exactly", n,"elements")
    a=list(map(int,input("enter elements: ").split()))

key=int(input("enter number to search"))
found=False

for i in range(len(a)):
    if a[i]==key:
        found=True
        count=count+1
        print("element found at position",i+1)
print("Number of occurrences:", count)
    
if found:
    print("element found")
else:
    print("not found")        
