# Dictionaries are the pair of keys and values 
d={} # empty set is a dictionary 
d2={1,2,3} # it will be a set 
d3={1:'hello',2:'fahim'} # it will be a dictionary 

print(type(d)) 
print(type(d2))
print(type(d3))
print(d3[2]) #it is like list but here there are no index value rather than there are the key values that can be accessed for data 

#CRUD operations 
a={1:10,2:20,3:30,4:40}
a[2] = 100 #updating the value of the key 
a[10] = 1000 # creating a new value that doesnt exist on the dictionaries 
del a[1] # delete operation 

# Traversing 
for i in a:
    print(i) # access the key values of a 

for i in a.values():
    print(i) # access the values of the keys 

for i in a:
    print(a[i])  # access the values of the keys 

# Deep copy 
b=a # here if we change any value of b then it also change the value of a also 

# shallow copy --> as deep copy changes the main array so we use shallow copy where if we change anything at b it never change any data form a
b = a.copy()