#Bubble Sort

#Bubble Sort is a sorting technique that compares two adjacent elements and swaps them if they are in the wrong order.

a=[]
n=int(input("enter no of elements"))
a=list(map(int,input("enter elements with spaces").split()))

while len(a) !=n:
    print("enter exact ",n,"elements")
    a=list(map(int,input("enter elements with spaces").split()))


for i in range(len(a)):
    for j in range(len(a)-1):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]



print("sorted elements",a)