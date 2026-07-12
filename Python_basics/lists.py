# python has 4 Data structures in python these are lists, tuples, sets and dictionaries 

#Mutable--> value of an object can be changed after creating the object ,No need to recreate the object again
a=[12,11,5.6,True]
a[1]=0
print(a)
# but string cannot be changed thats why its immutable 

# Duplicate --> Same data can be multiple times in an object its valid 
b=[10,12,10,10,20,20,10] #it's valid 

#Ordered
fruits=["Apple","Orange","Mango"]
#it follows the order like at 0 index Apple is stored it's fixed idx 1 Orange stored it's fixed

#Heterogeneous --> In an object multiple types of data can be stored 
data=[12,"Fahim",5.5,True,print(5)]

# creating lists with repeated elements 
num = [2]*5 # it will print 2 for 5 times 


numbers=[5,2,9,10,20,24,45]
numbers.append(23) # add value at the last of the object 
numbers.insert(2,5) # insert(index_value, new_value) Here particular index value can be changed 
numbers.extend({20,30,40}) # Add multiple element at the last of the object index
numbers.remove(5) # remove the value assigned but if there are multiple same value then the first occurance will be removed
numbers.sort() # sort the list in ascending order
numbers.reverse() # reverse the list order
numbers.clear() # remove all element from the list 

pooped_item= numbers.pop(3) # removes the data and stores the element from index3
index=numbers.index(5) # find the value of the index
count_5= numbers.count(5) #counts occurences of 5
print(numbers)

numbers.pop() # pop element from the last element if no index specified , work like stack 
del numbers[1] # deletes an element at a specified index 




#problem set
a=[10,20,-5,-45,34,-56,-74,3]

print("Positive Number: ")
for i in a:
    if i>0:
        print(i)
print("Negative Number: ")
for i in a:
    if i<0:
        print(i)

sum = 0;
for i in a:
    sum += i
avg = sum/len(a)
print(avg)

greatest = -999999
for i in a:
    if greatest<i:
        greatest=i
        idx=a.index(i)
print(greatest)
print(idx)
a.pop(idx)

greatest = -999999
for i in a:
    if greatest<i:
        greatest=i
        idx2=a.index(i)
print(greatest)
print(idx2)
