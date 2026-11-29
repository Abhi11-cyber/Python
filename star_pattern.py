r = int(input("enter number of rows:"))
for r2 in range(r):
    for c in range(r2,r):
        print(" ",end=" ") 
    for c in range(r2+1):
     print("*",end=" ")
    print(" ")

            