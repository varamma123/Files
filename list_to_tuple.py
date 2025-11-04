n=int(input("enter n numbers:"))
numbers=[]
for i in range(n):
    num=int(input(f"enter number {i+1} element:"))
    numbers.append(num)
print("list:",numbers)
print("list to tuple:",tuple(numbers))
