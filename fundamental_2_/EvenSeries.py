
x = int(input("enter  the  range  till  you   want  to  print  even and  odd  series : ")) 

# function  for  even  series 
def even_series(x):
    print("even series ")
    for i in range(0 , x+1 ):
        if(i%2==0):
            print(i)
        
        #  function for  odd series  
def odd_series(x):
    print("odd  series ")
    for i in range(0 , x+1 ):
        if(i%2!=0):
            print(i)


# function  calling
even_series(x)
odd_series(x)