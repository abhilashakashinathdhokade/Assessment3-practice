def merge(left,right):
    i=j=0
    result=[]

    while i<len(left) and j<len(right):
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while i<len(left):
        result.append(left[i])
        i+=1
    while j<len(right):
        result.append(right[j])
        j+=1
    return result

def merge_sort(arr):
    if len(arr)<=1:
        return arr

    mid=len(arr)//2

    left_arr=merge_sort(arr[:mid])
    right_arr=merge_sort(arr[mid:])

    return merge(left_arr,right_arr)

arr=list(map(int,input("enter elements using spaces").split()))
sorted=merge_sort(arr)
print("sorted:",sorted)                
        
