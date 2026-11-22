x= int(input("enter the  no. to check "))
if(x<=1 ):
    print("num is not prime ")
else:
    is_prime = True    #  assume  the  no. is  prime  and  check from  2  to   x-1 

    for i in range(2 , x):
         if(x%i==0):
            is_prime = False 
            break 

    if (is_prime == True ):
        print("num is prime  ")
    else : 
        print("num is not  prime ")