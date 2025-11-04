
print("Fisrt Problem")
w=float(input("Enter weight in kilograms "))
pounds=2.205*w
print(f"{w} in pounds are {pounds}")
print("Second Problem")
for i in range(8,90,3):
    print(i,end= ", ")
print("Third Problem")
s="python program is very very easy"
c=list(s)
print(c)
print()
print("Forth Problem")
s=(18,7,2,14)
print(max(s))


print()









print("Fifth Problem")

def fibnocci(num):
    if num==0:
        return 0
    elif num==1:
        return 1
    else:
        return fibnocci(num-1)+fibnocci(num-2)
print(fibnocci(6))









print()
