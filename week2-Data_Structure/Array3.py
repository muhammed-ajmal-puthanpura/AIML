max=int(input("enter the max value: "))
odd_list=[]
for i in range(1,max+1):
    if i%2==1:
        odd_list.append(i)
print(odd_list)