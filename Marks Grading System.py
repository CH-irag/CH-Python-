marks = int(input("Enter your Marks:"))
if(marks > 100):
    print("Marks can only be between 100 to 0") 
if(100 >= marks >= 90):
    print("Grade A")
elif(90 > marks >= 80):
    print("Grade B")
elif(80 > marks >= 70):
    print("Grade C")
elif(70 > marks >= 60):
    print("Grade D")    
elif(60 > marks >= 33):
    print("Grade E")
elif(33 > marks >= 0):
    print("Fail")     