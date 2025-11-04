n=int(input("Enter the number"))
armstrong=n
sum=0
while n!=0:
    r=n%10
    sum=sum+r*r*r
    n=n//10
if armstrong==sum:
    print("armstrong number")
else:
    print(" not an armstrong number")
