marks=[]
for i in range(5):
    num=int(input(f"enter the marks of {i+1} subject:"))
    marks.append(num)
print("marks of 5 subjects:",marks)
def average():
    total=sum(marks)
    avg=total/len(marks)
    print("average:",avg)
average()


