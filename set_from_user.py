n=int(input('enter the number of elements in the set:'))
number=set()
for i in range(n):
    num=int(input(f"enter the {i+1} element:"))
    number.add(num)
print("set:",number)
