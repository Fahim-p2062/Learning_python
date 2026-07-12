#python is an interpreted language 

#can print both char and num
print('Fahim');
print(5);
print('Fahim',5);

#Normally python print new line by default 
#To print on a same line we use end='' 
print("Learning python", end='');
print("You are beautiful");

#This is comment 
"""This is multiline comments
written in more than one line 
but it is not usually used 
"""

#variable 
# we can manually declare variable but if we want to declare any data type then type casting need to be done 
x=3;
y=int(5);
z=str(4);
s=float(2);
#variable name are case-sensitive

#Multiple variable can be there in python 
x,y,z= "red","green","blue";
print(x);
print(y);
print(z);

# one value can be assigned for multiple variable 
a=b=c="orange";
print(a);
print(b);
print(c);

# Finding the data Type 
print(type(x));

# Global Variables --> The variables that are created outside the function is known as global variables 
X='Fahim';
def myfunc():
    print("My name is " + X);

myfunc();
# if we want to make any variable global or change any global variable on any local function then use global keyword on the function to work with it 


# Data types 
"""
x="Hello world"            #this is str
x=5                        #this is int 
x=5.5                      #this is float 
x=1j                       #this is complex code 
x=["apple", "Banana", "Cherry"]        #this is list
x=tuple(("apple", "Banana", "Cherry"))

"""