#bubble sort
a=list(map(int,input("enter elements with spaces").split()))
swap=0


for i in range(len(a)):
    for j in range(len(a)-1):
        
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
            swap+=1


print("sorted list:",a)
print(swap)
print("lower",a[:3])
