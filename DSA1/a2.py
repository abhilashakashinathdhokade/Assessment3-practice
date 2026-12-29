a=[]
n=int(input("enter no.elements"))

a=list(map(int,input("enter elements with spaces").split()))

# for i in range(n):
#     num = int(input("Enter element: "))
#     a.append(num)

key=int(input("enter number to search"))
found=False

for i in range(len(a)):
    if a[i]==key:
        found=True
        break
if found:
    print("element found")
else:
    print("not found")        
