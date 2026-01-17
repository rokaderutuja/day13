
#count
fruits=("apple","banana","apple")
print(fruits.count("apple"))

#Unpack a tuple
a,b,c=10,20,30
print(a,b,c)

#create colour and print
colours=("Red","Green","Orange","Yellow","White","Black")
for colours in colours:
    print(colours)
    
    #Nested tuple 
    nested_tuple = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

element = nested_tuple[1][2]

print("Second row, 3rd element:", element)
