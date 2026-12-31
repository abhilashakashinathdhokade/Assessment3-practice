
#Example: Print even numbers


# for i in range(1,20):
#     if i%2 == 0:
#      print(i, end=" ")

# Sum of numbers from 1 to 10   

# i=1
# total=0

# while i <=10:
#    total =total+i
#    i=i+1
# print(total)   


# Print numbers from 1 to 30 excluding multiples of 3 using continue.

# for i in range(1,31):
#     if i%3 ==0:
#         continue
#     print(i , end=" ")

# i=0
# while i <=50:
#     if i==25:
#         break
#     print(i, end=" ") 
#     i=i+1       


#print numbers from 1 to 10 using a while loop and else. The else block should print "Loop completed" when the loop finishes normally
# i=1
# while i<=10:
#     print(i)
#     i=i+1
# else:
#     print("loop completed")   
# 


# i=1234
# sum=0
# while i>0:
#     digit=i%10
#     sum=sum+digit
#     i=i//10
# print(sum)

# count=0
# n=56789
# while n>0:
#     n=n//10
#     count=count+1
# print(count)    

n=int(input("enter a number"))
original=n
rev=0

while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10
if original==rev:
    print("palindrome")
else:
    print("not palindrome")        




      