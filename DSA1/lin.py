a=list(range(10,80))
key=int(input("num:"))
# print(a)

for i in a:
    if i==key:
        print("found")
        break
else:    
    print("not found")

    