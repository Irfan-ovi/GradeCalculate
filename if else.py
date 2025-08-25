a=input("Enter the students name:")
b=int(input("Enter the marks:"))
print(a,"marks is:",b)
if(b>100):
  print("Invald marks enter the valid marks")
  b=int(input("Enter the marks:"))
  print(a,"marks is:",b)
elif(b>=90):
  print(a,"grade is A")
  
  