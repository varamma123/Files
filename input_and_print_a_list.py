n=int(input("enter no of elements in the list:"))
numbers=[]
for i in range(n):
     num=int(input(f"enter number {i+1} element:"))
     numbers.append(num)
print("list:",numbers)
