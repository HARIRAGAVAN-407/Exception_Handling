try:
 username=input("ENTER THE NAME : ")
 password=int(input("ENTER THE PASSWORD:"))
 print("USERNAME : ",username)
 print("PASSWORD: ",password)
 print(username+"password")


except ValueError as e:
  print("VALUE ERROR",e)
except TypeError as e:
   print("TYPE ERROR",e)
except Exception as e:
  print("OHHH",e)