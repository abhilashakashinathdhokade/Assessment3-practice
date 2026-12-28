def partion(arr,low,high):
    pivot=arr[low]
    i=low
    j=high

    while i<=j:
        while arr[i]<=pivot and i<=high-1:
            i=i+1
        while arr[j]>=pivot and j>=low+1:
            j=j-1

        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[j],arr[low]=arr[low],arr[j]
    return j

def quick_sort(arr,low,high):
    if low<high:
        pindex=partion(arr,low,high)
        quick_sort(arr,low,pindex-1)
        quick_sort(arr,pindex+1,high)

arr=list(map(int,input("enter number with spaces").split()))
quick_sort(arr,0,(len(arr)-1))
print(arr)                