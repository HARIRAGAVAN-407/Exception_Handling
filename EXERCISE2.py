try:
    username=input("ENTER THE USER NAME : ")
except ValueError as e:
    print("INVALID USER NAME",e)

try:
    password=int(input("ENTER THE PASSWROD : "))


except ValueError as e:
    print("INVALID PASSWORD",e)
    
finally:
  print("ALL ARE DONE")



