year=int(input("enter the year:"))
def leap_year():
    if (year%100==0 or year%400==0 or year%4==0):
        print("leap year")
    else:
        print("Not a leap year")

leap_year()
            
        
    
         
