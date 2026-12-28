a=[100,10,5,3,120,76,87,55,200,150,1,2]
n=len(a)

for i in range(n-1):
    for j in range(n-i-1):
        if a[j]>a[j+1]:
            temp=a[j]
            a[j]=a[j+1]
            a[j+1]=temp

print(a)           