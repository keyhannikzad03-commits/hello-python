def hello_world():
 print("hello word")
 x=5
 print(x)
 y=12
 print(x+y)
 
 
#first_number=int(input(print("enter first number")))
#print(first_number)
#list_number=(1,2,3,4,5,6,7)


def first_for():
    for i in list_number:
         print(i*2)
         names=("reza","ali","karim")
         for i in names:
             print(i.upper())
             print(i.__len__())

#first_for()

def first_while():
    U=int(input("enter number one"))
    while U>=0:
        U-=1
        print("good")
        


def lenn():          
 number1=21544
 number1=str(number1)
 print(number1.__len__())
 print(number1)
 
 
def lennn():
 w=0    
 number2=int(input("enter number"))
     
 while number2 != 0:
         number2=number2//10
         w +=1
         
    
 print(w) 
        
lennn()     