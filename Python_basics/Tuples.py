# Immutable --> In lists data can be updated inserted but tuples nothing can be changed 
# Duplicate --> Duplicate data supports in tupple 
# ordered --> set are ordered so it can be accssed through index 
#Heterogeneous --> multiple types of data can be stored in one variable 
x=(1,2,3,4,5.5,print()) # this is a tuple 

#There are two methods in tuple 1) index 2) count
#index--> find the index value of first occurance of the data 
a=(1,2,2,5,5,5,3,5,7,5)
index = a.index(5)
print(index)
# count the accuracy of data in tuples 
count = a.count(5)
print(count)

# by using tuple we can unpack the value 
b,c,d,e=(1,2,3,4)
print(c)