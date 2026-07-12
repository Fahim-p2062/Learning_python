"""
Equals: a == b
Not Equals: a != b
Less than: a < b
Less than or equal to: a <= b
Greater than: a > b
Greater than or equal to: a >= b
"""

a=33
b=43
if b>a : 
    print("b is greater than a") # this is valid but if we dont give any space at the block first then there must be an error 
    # this is called identation on python , while other language use curly bracket python simply use space at first 
elif a==b:
    print("b is equal to a")  #elif is used in multiple condition setup 
else:  # else is an fallback ( used when no conditions are working)
    print("its invalid")  # make sure at last there will be an error if any default condition is need to be applied


#for loop 
for i in range(2, 11, 2):  # Here range(start, stop, step) 3 steps are there 
    print(i)

#with else 
for i in range(3):
    print(i)
else:
    print("Loop Finished")


#while loop 
i = 1

while i <= 5:
    print(i)
    i = i + 1

# Function in python 
