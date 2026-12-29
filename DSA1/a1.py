#linaer search

#checking an element of list one by one until we find the required element

a=[10,20,30,40,50]
key=int(input("enter a number: "))

found=False

for i in range(len(a)):
    if a[i]==key:
        found=True

if found:
    print("found")
else:
    print("not found")    