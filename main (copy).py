a=input("Enter the students name:")
b=int(input("Enter the marks:"))
print(a,"marks is:",b)
if(b>100):
    print("Invald marks enter the valid marks")

elif(b>=90):
    print(a,"grade is A")
elif(b<=89 and b>=80):
    print(a,"grade is B")
elif(b<=79 and b>=70):
    print(a,"grade is C")
else:
    print(a,"grade is D")