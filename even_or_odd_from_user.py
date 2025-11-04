n=int(input("enter n numbers:"))
numbers=[]
even_count=0
odd_count=0
for i in range(n):
    num=int(input(f"enter number {i+1} element:"))
    numbers.append(n)
    if(num%2==0):
        even_count+=1
    else:
        odd_count+=1
print("even:",even_count)
print("odd:",odd_count)
      
