"""a = input("my name is:")
b = int(input("my age is:"))
print(a)
print(b)"""

# get input from user and print it
"""a = input("enter your name:")
b = int(input("enter your age:"))
print("my name is", a)
print("my age is", b)
"""
# if else condition
"""a = int(input("enter your mark:"))
if a>35:
    print("you are pass")
else :
    print ("you are fail")"""

# for loop
"""for i in "apple":
    print(i)"""

"""for i in range (1,11):
    print(i,"X 2 =" ,i*2)"""

# print between a to b numbers using for loop
"""a=int(input (" enter a nunmber a:"))
b=int(input("enter a number b:"))
for i in range (a+1,b):
    print(i)"""

# print even numbers between a to b and count even numbers
"""a=int(input("enter a number a:"))
b=int(input("enter a number b:"))
count=0
for i in range (a+1,b):
    if i%2==0:
        print(i)
        count=count+1
print("total even numbers are:",count)"""

# print odd and even numbers between a to b and count odd and even numbers
"""a = int(input("enter a number a:"))
b = int(input("enter a number b:"))
o_count = 0
e_count = 0
for i in range(a+1, b):
    if i % 2 == 0:
        print(i)
        e_count = e_count+1
    else:
        print(i)
        o_count = o_count+1

print("total odd numbers are:", o_count)
print("total even numbers are:", e_count)
"""

# count the nunber which are divisible by 3 and 5 between a to b
"""a = int(input("enter a number a:"))
b = int(input("enter a number b:"))
count=0
for i in range (a+1,b):
    if i%3==0 and i%5==0:
        print(i)
        count=count+1
        print("total numbers are:",count)
"""

# entering any 10 numbers  and find their sum and average
"""a=[]
print("enter 10 numbers:")
for i in range(10):
    num= int(input("enter a number" +str(i+1)+":"))
    a.append(num)
    print(a)

sum=0
for i in a:
    sum = sum+i
print("sum of 10 numbers is:",sum)
avg=sum/10
print("average of 10 numbers is:",avg)  """

# Nested for loop
"""for i in range(1, 5):
    print("week", i)
    for j in range(1, 8):
       print("day", j)"""


# While loop
"""answer = input("should i stop ?")
while answer != "yes":
    print("oh shit")
    answer = input ("should i stop ?")"""

# defining a function
"""def my_func():
       print("hello ")
        name = input("enter your name : ")
        print("nice to meet you",name)
 my_func()"""

# function with parameters
"""def my_func(greetings):
     print("hello ")
     name = input("what's your name : ")
     print(greetings, name)
my_func("nice to meet you")
my_func("how are you doing")
my_func("what's up")
"""

# function that return value with parameters
"""def cube(x):
    return x*x*x
result = cube(3)
print(result)"""

# function with default value for an prameter
"""def my_func(greetings, name = None):
     print("hello ")
     if name == None :
      name = input("enter your name : ")
     print("nice to meet you", name)
     print(greetings,name)
my_func("how are you doing",)"""


# membership operator
"""numbers = [1,4,'2',8,5]
print (2 in numbers)
print (10 not in numbers)"""

# logical operators
# or operator
"""a = 10
b = 5
statement1 = (a==10)
statement2 = (b==10)
print (statement1 or statement2)"""

# string replication
"""a = "hellooo"
print(a*1000)"""

# string concatenation
"""str1="hello"
str2="stalin"
print (str1+" "+str2)"""

# string replication and concatenation
"""stars = "*"*20
greetings = "happy " + " holidays"
print(stars, greetings, stars ,sep='\n')"""

# to find average of 3 numbers
"""a=int(input("enter a number 1 : "))
b=int(input("enter a number 2 : "))
c=int(input("enter a number 3 : "))
print ("average of the 3 numbers is :", (a+b+b)/3)"""


# to find the value of the equation a**3+2bc+c**2
"""a = int(input("enter a value of a : "))
b = int(input("enter a value of b : "))
c = int(input("enter a value of c : "))
print("the value of the equation a**3 + 2bc + c**2 is :", (a**3)+(2*b*c)+(c**2))
"""

# nested if
"""age = int(input("enter your age : "))
eat_pizza = input("do you eat pizza ? : ")
exercise = input("do you exercise regularly ? : ")
if age > 30 :
    if eat_pizza :
        print("unfit")
    else:
        print("fit")
else:
    if exercise:
        print("fit")
    else:
        print("unfit")  """

# ternary operator
"""age = int(input("enter your age : "))
print("child" if age <18 else "adult")  """


# finding odd or even using ternary operator
"""a = int(input("enter a number :"))
print("even" if a %2 == 0 else "odd")"""

# iterative statements
# for loop -- know how many number of iterations that time we can use for loop
"""a = 10
for i in range(8):
    print(a*1)"""

"""a = 10
for i in range(8,15,2): #8 la start aagi 14 vara pogum 2 va increment aagum 8 ka aprm 10 ka aprm 12 ka aprm 14 vara varum
    print(a*i)"""

# while loop -- when we don't know how many number of iterations that time we can use while loop it would run until the condition is false
"""count = 0
while count < 10 :
    print("hello")
    count +=1"""

# empty statement using pass keyword
"""a = int(input("enter a number :"))       
if a %2 ==0:
    pass"""  # ithu oru empty statement ah irukum indha line la indha if condition true aagiruntha enna action panna mudiyathu so pass keyword use

# jump statement using break and continue
# continue statement
"""for i in range (1,11):
    if i == 5:
        continue # ithu 5 ah skip pannum
    print(i)"""

# break statement
"""for i in range(1, 11):
    if i == 5:
        break  # ithu vanthu 5 ku aprm loop ah mudichidurom
    print(i)"""

# for loop with else statement
"""for i in range(1,6):  
    print(i)
else:
    print("successfully completed the loop")"""  # inga vanthu first 1 to 5 vara print aagum aprm for loop mudium aduthathu else block la poi print aagum

# for loop with break statement and else statement
"""for i in range(1,6):  
    if i == 4:
        break
    print(i)
else:           
    print("successfully completed the loop")"""  # inga vanthu first 1 to 3 vara print aagum aprm for loop mudium aduthathu else block la poi print aagathu karanam for loop la break statement irukum so loop complete aavathu illai
# normal ah for loop mudinchuna matram else block la poi print aagum break statement iruntha else block la poi print aagathu


# for loop with continue statement and else statement
"""for i in range(1,6): 
    if i == 4:
        continue
    print(i)                
else:
    print("successfully completed the loop")"""  # inga vanthu first 1 to 5 vara print aagum aprm for loop mudium aduthathu else block la poi print aagum
                                # inga vanthu 4 ah skip pannum but loop complete aagum so else block la poi print aagum

# nested for loop
"""n = int(input("enter a number : "))
for j in range(1, n+1):          # j ku 1 la start aagi n vara pogum
    for i in range(1,j+1):       # intha loop j vara pogum
        print(i, end="")                                                 
    print() # new line"""

# list and methods
# count
"""fruits = ["apple", "banana", "cherry", "apple"]  
print(fruits.count("apple"))"""  # inga apple 2 times irukum so output 2 ah varum

# append
"""fruits = ["apple", "banana", "cherry"]   
fruits.append("orange")
print(fruits)"""          # inga orange fruits list la add aagum

# index
"""fruits = ["apple", "banana", "cherry"]
# print(fruits.index("banana"))     # inga banana 1st index la irukum so output 1 ah varum
# inga cherry ku index value print aagum
print("Index:", fruits.index("cherry"))"""

#empty a list
f"""ruits = ["apple", "banana", "cherry"]
fruits.clear()
print(fruits)"""           # inga fruits list empty ah aagum

#to find the min and max 
"""numbers =[3.8,9,4,2,5,]
print(min(numbers))         #inga minimum value print aagum
print(max(numbers)).        #inga maximum value print aagum"""

#insert method
"""fruits = ["apple", "banana", "orange" , "cherry"]
fruits.insert(2,"kiwi")      #inga 2nd index la kiwi add aagum
print(fruits)"""

#sorting
"""list1 =[0,6,8,3,7,1,2]
list2 =[12,3,7,10,9,15]
list1.extend(list2)           #intha line vanthu list1 um list2 um combine pannum
print(list1)
print("before sorting")
list1.sort().                 #intha line thaan list1 ah ascending order la sort pannum
print (list1)
print("after sorting")"""

# reverse sorting
"""list1 = [0,6,8,3,7,1,2]
list2 = [12,3,7,10,9,15]
list1.extend(list2)
print(list1)
print("before revese sorting")
list1.sort(reverse=True)        # intha line thaan list1 ah descending order la sort pannum
print(list1)
print("after reverse sorting")"""

#sum of items in a list
"""list1 = [0, 6,8,3,7,1,2]
print(sum(list1))"""

#to find the length of the list
"""list1 = [0,3,4,7,8,9,10]
print(len(list1))"""

#mutability of list
"""list1 = [1,2,3,4,5]
list1[0] = 10000       #inga 0th index la irukura value 1 ah 10000 ah maathidum
print(list1)"""

#pop  method or remove method rendum use pannalam oru item ah list la irunthu remove pannrathu ku
"""fruits = ["apple", "orange", "mango" , "watermelon"] 
fruits.pop(2)         #inga 2nd index la irukura mango ah remove pannum
print(fruits)"""

#nested list
"""list = [[1,2,3,4,5],[6,7,8,9,10]]
print(list[0][3])"""  #inga 0th index la irukura list la 3rd index la irukura value print aagum output 4 ah varum

#tuples 
"""tup = (1,2,3,4,5)
print(type(tup))"""
#length of tuple
"""tup = (1,2,3,4,5)
print(len(tup))"""
#min and max of tuple
"""tup = (1,2,3,4,5)
print(min(tup))
print(max(tup))"""
#count method in tuple
"""tup = (1,2,2,2,3,3,3,3,4,5)
print(tup.count(2))"""

#traverse a tuple using for loop
#method - 1
"""tup = ["apple", "orange", "manago", "grape", "kiwi"]
for i in range(len(tup)):
    print(tup[i])"""

#method - 2
""""tup = ["apple", "orange", "manago", "grape", "kiwi"]
for i in tup:
    print(i)"""

#slicing 
"""a = "hello stalin"
print(a[0:5])  # inga 0th index la irukura value la start aagi 5th index vara print pannum but 5th index la irukura value print pannathu so output hell o ah varum
print(a[:5])   # inga 0th index la irukura value la start aagi 5th index vara print pannum but 5th index la irukura value print pannathu so output hell o ah varum
print(a[6:])   # inga 6th index la irukura value la start aagi string oda end vara print pannum
print(a[::2]) """ # inga string la irukura values la 2 by

